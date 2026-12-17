#!/usr/bin/env python3
"""
learnings.py - standing constants and audit helpers from LEARNINGS.md (v3.8.0, 2026-12-16).

Single source of truth for the values learned Nov 15 - Dec 14, 2026: identification
rules, selective subject/backdrop editing, Dumbleton/Sudhir numbers, Adobe-first
routing, print/signature/EXIF specs and honesty gates. Engine-specific values are
labelled by engine: the calibrated house look in photo_develop.py/calib.json is NOT
overwritten by the Adobe-engine starting points below.
"""
import hashlib, os
from pathlib import Path

# --- Export (Adobe engine: Quality 12 Maximum; headless engine: q97/q100 4:4:4) ---
EXPORT = dict(adobe_jpeg_quality=12, headless_jpeg_quality=97, print_master_quality=100,
              subsampling=0, colour_space='sRGB', embed_icc=True, bit_depth=8, ppi=300,
              print_sharpening='Matte Paper Standard', web_sharpening='subject-masked only')

# --- Signature: handwritten "Sm..", bottom-right (real PNG asset, never committed) ---
SIGNATURE = dict(text='Sm..', width_frac=0.0525, margin_frac=0.01, opacity=0.85,
                 dark_on_bright_corner_mean_gt=185,
                 script_font_is_approximation=True)  # flag in manifest if ever rendered

# --- EXIF ---
ARTIST = os.environ.get('RTJ_ARTIST', 'Sanjeev Mishra')
def copyright_text(year):
    return f'\u00a9 {ARTIST} {year}'

# --- Standing booleans (Sanjeev's rules govern) ---
# Mark Dumbleton does NOT enable profile corrections on wildlife images; Sanjeev's
# standing rule is ON. Conflict flagged, not silently overridden (LEARNINGS.md s3.6).
PROFILE_CORRECTIONS_ON = True
CHROMATIC_ABERRATION_ON = True
NO_CROP_BY_DEFAULT = True          # batch/identification work; print crop needs approval+reason
SELECTIVE_SUBJECT_BACKDROP = True  # subject and backdrop adjusted separately, always
ADOBE_FIRST_ON_SURFACE = True      # Dec 14, 2026: use his Adobe; headless = fallback/comparison
WORKER_POOL = 2                    # 4 workers saturated the Surface on Dec 13, 2026

# --- Denoise by ISO (Adobe AI Denoise starting points; hard ceiling below default 50) ---
DENOISE_CEILING = 49
COLOUR_NOISE_REDUCTION = 32        # ~30, judged at 200%
def denoise_for_iso(iso):
    if iso is None:
        return 30
    if iso >= 3200:
        return 40
    if iso >= 1600:
        return 35
    if iso >= 800:
        return 30
    return 20

# --- Adobe Camera Raw starting point (Adobe engine only; house look stays calibrated) ---
CAMERA_RAW_START = dict(contrast=12, highlights=(-50, -45), shadows=(20, 28), whites=(26, 38),
                        blacks=(12, 16), texture=12, clarity=10, vibrance=(14, 16),
                        saturation=(-6, -2), green_saturation=(-28, -18),
                        yellow_saturation=(-16, -10), orange_saturation=4, green_luminance=-6,
                        vignette=-14, vignette_midpoint=42, vignette_feather=78,
                        exposure_clamp_ev=0.30,
                        sharpen=dict(amount=62, radius=0.8, detail=18, masking=32),
                        subject_unsharp=dict(amount_pct=58, radius_px=1.1, threshold=2),
                        capture_sharpening_ref=40)

# --- Selective stage strengths ---
SELECTIVE = dict(backdrop_saturation_factor=0.80, backdrop_photoshop_saturation=-24,
                 backdrop_darken_factor=0.955, backdrop_levels_gamma=0.94, backdrop_blur_px=1.1,
                 subject_vibrance_factor=1.07, subject_saturation=4,
                 core_highpass_px=3.2, core_softlight_opacity=0.34,
                 mask_contract_px=9, mask_feather_px=14, selection_feather_px=2)

# --- Honesty strings: never upgrade these claims (LEARNINGS.md s1.8, s6, s8) ---
HONESTY = dict(
    sudhir_samples='Sudhir Shivaram free-sample lessons were NOT watched (player access-denied, '
                   'no transcript); points come from verified curriculum + public tutorials.',
    coverage='NAS Photos search resumed Dec 14, 2026 but is NOT complete; six iCloud ZIP '
             'archives (~168 GB) remain unsearched; Craig the tusker candidates are unconfirmed.',
    automated='Automated pipeline output is not manual Lightroom/Adobe editing; mask edges '
              'audited at sheet scale unless a 200% pilot audit is recorded.',
    ranking="Rankings are Muse's, pending Sanjeev's verdict; JPEG-source files are excluded "
            'from best-raw rankings.')

MANUAL_REDO_FLAGS = ('pale/hazy (targeted backdrop dehaze + stronger denoise)',
                     'dark shaded subject (subject shadow lift)',
                     'clipped sky >4% (manual highlight recovery)',
                     'rejected mask (gentle fallback used, labelled)',
                     'distant small subject (crop decision for Sanjeev)')


def fingerprint(paths):
    """(count, total_bytes, sha256 of name+size list) for originals-untouched assertion."""
    h = hashlib.sha256(); total = 0
    for p in sorted(Path(p) for p in paths):
        size = p.stat().st_size; total += size
        h.update(f'{p.name}:{size}\n'.encode())
    return len(list(paths)), total, h.hexdigest()


def assert_originals_untouched(before, after):
    if before != after:
        raise RuntimeError(f'ORIGINALS CHANGED: before={before} after={after}')
    return True


def crop_warnings(crop, gaze=None, horizon_frac=None):
    """Warnings, never silent edits: gaze space + never split horizon/land equally."""
    warns = []
    if crop and NO_CROP_BY_DEFAULT:
        warns.append('crop applied: approval + reason must be recorded in plan/manifest')
    if gaze in ('left', 'right') and crop:
        x, y, w, h = crop
        space = x if gaze == 'left' else 1 - (x + w)
        behind = 1 - (x + w) if gaze == 'left' else x
        if space < behind:
            warns.append(f'gaze space: animal looks {gaze} but larger space is behind it')
    if horizon_frac is not None and 0.45 <= horizon_frac <= 0.55:
        warns.append('horizon/land split is near-equal: weight toward the dramatic element')
    return warns


def clipped_highlight_pct(arr_u8):
    """Percent of pixels at/near white clip; >4% sky clipping flags manual recovery."""
    import numpy as np
    return float((arr_u8.max(axis=2) >= 250).mean() * 100)


def verify_output(path, expect_ppi=300):
    """Verify from the written file: opens, non-zero, dimensions, ppi, EXIF artist/copyright."""
    from PIL import Image
    p = Path(path); problems = []
    if not p.exists() or p.stat().st_size == 0:
        return [f'{p.name}: missing or empty']
    try:
        with Image.open(p) as im:
            im.verify()
        with Image.open(p) as im:
            dpi = im.info.get('dpi', (0, 0))[0]
            if abs(dpi - expect_ppi) > 1:
                problems.append(f'{p.name}: dpi {dpi} != {expect_ppi}')
            if not im.info.get('icc_profile'):
                problems.append(f'{p.name}: no embedded ICC profile')
            ex = im.getexif()
            if not ex.get(0x013B):
                problems.append(f'{p.name}: EXIF Artist missing')
            if not ex.get(0x8298):
                problems.append(f'{p.name}: EXIF Copyright missing')
    except Exception as e:
        problems.append(f'{p.name}: does not open ({e})')
    return problems


# --- Gaze space (Sanjeev feedback 16 Dec 2026, golden leopard A96I8842) ---
# "The leopard is looking to the right, reprocess the image and add more space
# in the direction of the gaze. Use this as a learning, always try and add
# space in the direction of the gaze." Loved version: GitHub code 3.7.0 (C).
GAZE_MAX_SHIFT_FRAC = 0.15   # recrop shift cap, fraction of frame width
GAZE_SPAN_WARN_FRAC = 0.90   # subject wider than this: crop cannot create space

def gaze_crop(subject, gaze, aspect=None):
    """Recrop fractions (x,y,w,h) giving more space ahead of the gaze than behind.

    subject: (x,y,w,h) fractions of full frame. gaze: 'left'|'right'|'up'|None.
    Returns (crop_or_None, warnings). Recrop only -- never fabricate canvas
    extension for competition/print masters. Aspect preserved by trimming the
    behind side and the opposite vertical edge proportionally (anchor top for
    left/right gaze so headroom is protected; anchor bottom for up gaze).
    """
    if gaze not in ('left', 'right', 'up') or not subject:
        return None, []
    sx, sy, sw, sh = [float(v) for v in subject]
    warns = []
    if gaze in ('left', 'right') and sw > GAZE_SPAN_WARN_FRAC:
        return None, [f'gaze space cannot be created by crop: subject spans '
                      f'{sw:.0%} of width looking {gaze}; flag for wider '
                      f'original / destination-aspect decision, do not extend canvas']
    if gaze == 'up':
        ahead, behind = sy, 1 - (sy + sh)
        if ahead > behind:
            return None, []
        shift = min(GAZE_MAX_SHIFT_FRAC, (behind - ahead) / 2 + 0.02)
        # remove from bottom, trim width proportionally to keep aspect, centred
        h = 1 - shift; w = h  # fractions: equal w/h fractions preserve frame aspect
        x = max(0.0, min(1 - w, sx + sw / 2 - w / 2))
        return (round(x, 4), 0.0, round(w, 4), round(h, 4)), warns
    ahead = (1 - (sx + sw)) if gaze == 'right' else sx
    behind = sx if gaze == 'right' else (1 - (sx + sw))
    if ahead > behind:
        return None, []
    shift = min(GAZE_MAX_SHIFT_FRAC, behind, (behind - ahead) / 2 + 0.03)
    if shift <= 0.01:
        return None, [f'gaze space tight looking {gaze} and no behind-space to '
                      f'recrop; flag, do not extend canvas']
    w = 1 - shift
    h = w  # fractions: equal w/h fractions preserve frame aspect
    x = shift if gaze == 'right' else 0.0
    return (round(x, 4), 0.0, round(w, 4), round(h, 4)), warns
