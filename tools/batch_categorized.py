#!/usr/bin/env python3
"""
batch_categorized.py - reprocess a categorized wildlife folder with the GitHub pipeline.
Version 3.8.0 - 2026-12-16 (gaze-space release)

Input:  <root>/<Category>/<originals>  (RAW and/or JPEG-source)
Output: <root>/Processed - GitHub <YYYY-MM-DD>/<Category>/<stem>_expert.jpg
        + manifest.csv + gaze_flags.csv in the output root.
Originals are never modified (fingerprint asserted before/after).

RAW files go through raw_to_jpeg.process (develop -> expert finish -> tone,
no 3x upscale, no sign unless signature assets found). JPEG-source files get
expert_finish + print tone only, labelled JPEG-source in the manifest.

Gaze space (Sanjeev, 16 Dec 2026): optional --gaze-plan JSON mapping
"<Category>/<filename>" or filename -> {"gaze": "left|right|up",
"subject": [x,y,w,h]}. Where ahead-space <= behind-space the crop shifts
opposite the gaze (learnings.gaze_crop, max 15%); edge-to-edge subjects are
flagged in gaze_flags.csv, never canvas-extended.

Usage:
  python tools/batch_categorized.py --root "C:\\Users\\sanje\\Desktop\\Good Photos Categorized" [--date 2026-12-16] [--gaze-plan plan.json] [--workers 2]
"""
import argparse, csv, json, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import learnings  # noqa: E402

RAW_EXT = {'.cr2', '.cr3', '.nef', '.nrw', '.arw', '.raf', '.dng', '.orf', '.rw2'}
JPG_EXT = {'.jpg', '.jpeg'}
SKIP_DIRS = {'Processed', 'Best Images', 'Dupe_Images'}


def process_one(job):
    root, cat, name, out_root, gaze_entry = job
    src = Path(root) / cat / name
    out_dir = Path(out_root) / cat
    out_dir.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE))
    import raw_to_jpeg, expert_finish, print_tone, sign_image
    logs = []
    o = dict(finish=True, tone=True, upscale=False, sign=True)
    if gaze_entry:
        o.update(gaze_entry)
    try:
        if src.suffix.lower() in RAW_EXT:
            sig_dir = sign_image.find_sig_dir(None)
            if sig_dir:
                sign_image.load_signatures(sig_dir)
            else:
                o['sign'] = False
            r = raw_to_jpeg.process(src, out_dir, o, sig_dir if o['sign'] else None,
                                    logs.append)
            return dict(category=cat, original_filename=name, source_type='raw',
                        status='processed', output=r['outputs'][0],
                        gaze=o.get('gaze', ''), crop=str(r.get('crop') or ''),
                        gaze_warnings='; '.join(r.get('gaze_warnings') or []),
                        ev=round(r['ev'], 2), log=' | '.join(logs))
        # JPEG-source: expert finish + tone, gaze recrop first if planned
        from PIL import Image
        import numpy as np, tempfile
        im = Image.open(src).convert('RGB')
        warns, crop = [], None
        if o.get('gaze') and o.get('subject'):
            crop, warns = learnings.gaze_crop(tuple(o['subject']), o['gaze'])
            if crop:
                W, H = im.size
                x, y, w, h = crop
                im = im.crop((int(x * W), int(y * H), int((x + w) * W), int((y + h) * H)))
        with tempfile.TemporaryDirectory() as td:
            tmp_in, tmp_out = Path(td) / 'in.png', Path(td) / 'out.png'
            im.save(tmp_in)
            expert_finish.run(str(tmp_in), str(tmp_out))
            out_im = Image.open(tmp_out).convert('RGB')
        arr = np.asarray(out_im).astype(np.float32) / 255
        rep = []
        arr = print_tone.tone(arr, report=rep)
        out_im = Image.fromarray((arr * 255 + 0.5).astype(np.uint8))
        ex = out_im.getexif()
        ex[0x013B] = learnings.ARTIST
        ex[0x8298] = learnings.copyright_text(time.strftime('%Y'))
        ex[0x010E] = src.stem
        std = out_dir / f'{src.stem}_expert.jpg'
        out_im.save(std, 'JPEG', quality=learnings.EXPORT['headless_jpeg_quality'],
                    subsampling=0, dpi=(300, 300), exif=ex)
        return dict(category=cat, original_filename=name, source_type='JPEG-source',
                    status='processed', output=str(std), gaze=o.get('gaze', ''),
                    crop=str(crop or ''), gaze_warnings='; '.join(warns), ev='',
                    log='jpeg expert finish + tone: ' + (rep[0] if rep else ''))
    except Exception as e:
        return dict(category=cat, original_filename=name,
                    source_type='raw' if src.suffix.lower() in RAW_EXT else 'JPEG-source',
                    status=f'FAILED: {e}', output='', gaze=o.get('gaze', ''),
                    crop='', gaze_warnings='', ev='', log=' | '.join(logs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--date', default=time.strftime('%Y-%m-%d'))
    ap.add_argument('--gaze-plan')
    ap.add_argument('--workers', type=int, default=2)
    a = ap.parse_args()
    root = Path(a.root)
    out_root = root / f'Processed - GitHub {a.date}'
    if out_root.exists() and any(out_root.iterdir()):
        print(f'REFUSED: output exists and is not empty: {out_root}')
        sys.exit(5)
    gaze_plan = json.load(open(a.gaze_plan)) if a.gaze_plan else {}
    jobs, originals = [], []
    for cat_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        if cat_dir.name in SKIP_DIRS or cat_dir.name.startswith('Processed'):
            continue
        for f in sorted(cat_dir.iterdir()):
            if f.is_file() and f.suffix.lower() in RAW_EXT | JPG_EXT:
                originals.append(f)
                entry = gaze_plan.get(f'{cat_dir.name}/{f.name}') or gaze_plan.get(f.name)
                jobs.append((str(root), cat_dir.name, f.name, str(out_root), entry))
    before = learnings.fingerprint(originals)
    print(f'{len(jobs)} images -> {out_root} (workers={a.workers})')
    out_root.mkdir(parents=True, exist_ok=True)
    rows = []
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(process_one, j): j for j in jobs}
        for i, fut in enumerate(as_completed(futs), 1):
            r = fut.result()
            rows.append(r)
            print(f'[{i}/{len(jobs)}] {r["category"]}/{r["original_filename"]}: {r["status"]}')
    learnings.assert_originals_untouched(before, learnings.fingerprint(originals))
    rows.sort(key=lambda r: (r['category'], r['original_filename']))
    with open(out_root / 'manifest.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    flags = [r for r in rows if r['gaze_warnings']]
    with open(out_root / 'gaze_flags.csv', 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(flags)
    ok = sum(1 for r in rows if r['status'] == 'processed')
    print(f'done: {ok}/{len(rows)} processed, {len(flags)} gaze flags, originals untouched {before}')
    sys.exit(0 if ok == len(rows) else 4)


if __name__ == '__main__':
    main()
