# Changelog

## raw-to-jpeg 3.8.0 — 2026-12-16 (gaze-space release)

Sanjeev feedback 16 Dec 2026 on golden leopard A96I8842 (Loved GitHub C):
always add more space in the direction of the gaze.

### Added
- `tools/learnings.py gaze_crop()` — recrop so space ahead of gaze exceeds
  space behind (max 15% shift, aspect kept, headroom anchored); edge-to-edge
  subjects (>90% width) warn "gaze space cannot be created by crop" instead
  of extending canvas. Upward gaze removes from the bottom.
- `raw_to_jpeg.py --gaze left|right|up` (with `--subject`, or plan `gaze`).
- `tools/batch_categorized.py` — reprocess a categorized folder (RAW +
  JPEG-source) into `Processed - GitHub <date>/<Category>/` with
  manifest.csv + gaze_flags.csv; originals fingerprint-asserted.
- LEARNINGS.md s10 quoting Sanjeev's feedback.


## raw-to-jpeg 3.7.0 — 2026-12-14 (identification, selective editing, Adobe-first)

### Added
- `LEARNINGS.md` — the standing system since processing began: Dec 12 identification rules
  (look first, count never estimate, exact match, raw picks shown before processing, exhaustive
  search + coverage honesty: NAS incomplete, iCloud ZIPs unsearched, Craig unconfirmed),
  selective subject/backdrop (elephants/Kilimanjaro separately), gaze space, never-equal
  horizon split, Mark Dumbleton 7 habits + exact numbers, Sudhir points with the permanent
  not-watched honesty note, print/signature/EXIF specs, Dec 13 164-photo batch limits.
- `tools/learnings.py` — constants + audit helpers (denoise by ISO below 50, export/signature/
  EXIF specs, profile-corrections-ON with Dumbleton conflict noted, Adobe Camera Raw starting
  point labelled Adobe-engine, honesty strings, originals fingerprint, crop warnings,
  clipped-highlight flag, output verification from the written file).
- Workflow: identification section, engine routing (Adobe first on the Surface, headless
  fallback/comparison, separate Adobe output folder, unlocked-session requirement), pilot
  gate (Step 2c), philosophy rules 16-20.

### Changed
- Version strings synced to 3.7.0 (README/HOW_TO_RUN/workflow/slash command had drifted to
  3.0.0-3.2.0). README "no Adobe required" scoped to the headless route.
- sign_image: dark signature only when corner mean > 185 (was 128).

### Fixed
- Finished JPEGs dropped EXIF (only ICC/dpi carried): Artist/Copyright/ImageDescription now
  written and verified; photo_develop copyright carries the year.
- expert_finish: rejected subject mask (fraction <0.005 or >0.90) now degrades to a gentle
  labelled fallback instead of forcing a hard mask (7 such cases in the Dec 13 batch).
- raw_to_jpeg asserts originals count+bytes unchanged across the batch and records engine,
  source type, crop, clipped-highlight % and honesty fields in the results JSON.

## raw-to-jpeg 3.6.0 — 2026-11-23 (no-glow rendering, golden-light grade)

### Fixed
- Glow around subjects against sky (giraffe 0192): develop clarity now uses an edge-aware base
  instead of a Gaussian, guided-filter eps 0.06 -> 0.02; finish feathers strictly inside the animal
  and its face/eye lift can no longer touch the background (a light blob in 9283's sky).

### Added
- `"golden": 1.0` plan option (print_tone.golden): golden highlights + warm shadows for
  early-morning / evening light.
- Workflow rules 10-15: no glow, gaze side, find a whole-tail frame, animal's own left/right eye,
  frame with natural props, golden light should look golden.

## raw-to-jpeg 3.5.0 — 2026-11-23 (photographer's processing philosophy)

### Added
- tools/print_tone.py — print tone stage in raw_to_jpeg: black anchor, mid-tones <= 128,
  highlight shoulder for sunlit animals, optional warmth (`"warm"` in the plan), `decool()` for
  teal casts on white fur. Fixes the repeatedly flagged over-exposed rhinos / eland (8387, 8397,
  8473, 9125, 8612).
- tools/eye_sharpen.py — tack-sharp eyes with halo clamping, speck clean and iris tint restore.
- Workflow: "Processing philosophy" — eyes, lead room, never cut the subject, no dead space,
  bokeh, print exposure, warmth, damage check, eyes-open frames.

### Fixed
- expert_finish: glow outline around subjects against smooth sky/grass (feather now inside the
  edge, guided-filter snapped; even background burn). Teal cast on pale fur removed in the finish.

## raw-to-jpeg 3.4.0 — 2026-11-23 (delivery gate)

### Fixed
- Stale files from earlier runs could sit next to the new finals (Laikipia: rejected 8533/8603 were
  still in `Processed\signed` when the work was reported as done). Every run now writes to a NEW
  dated folder `Processed/<date> final`, and a non-empty `--output` is refused (exit 5) unless
  `--allow-existing`.

### Added
- tools/verify_delivery.py — `manifest` records exactly the approved files (name, size, sha256) and
  refuses a folder holding anything unapproved; `check` compares a local folder or remote listings
  (device bridge) with the manifest and prints PASS/FAIL with every EXTRA / MISSING / SIZE problem
  (exit 3 on FAIL).
- raw_to_jpeg runs manifest + check at the end of every clean batch (exit 6 if verification fails).
- Workflow Step 6 is now a mandatory delivery gate: no handover without a PASS against the folder
  the photographer actually looks at; the PASS report is part of the handover.

## raw-to-jpeg 3.3.0 — 2026-11-20 (print-business review of Laikipia)

### Fixed
- Auto exposure blew out bright / hazy / sunlit scenes (Laikipia _U4A8533 at +2.15 EV, _U4A8603,
  sunlit rhinos): highlights are now capped at the camera's own p95 (max 238, <0.3 % clipped) and
  high-key scenes get no extra brightening. Low-key scenes unchanged (_U4A0059 approved result kept).
- Glow halos along subject edges against bright backgrounds: tighter edge-aware tone mapping
  (eps 0.25 -> 0.06) and the finish's light pool now fades where the background is brighter than
  the animal (Laikipia _U4A8380 rhinos).
- Blue shadows on grey animals (shade WB + vibrance): blue-leaning darks are pulled to neutral.

### Added
- Print-worthy selection rules in the workflow (wall-print standard, no hidden faces, no backs,
  no look-aways, no redundancy, crop distractions, separate camouflaged subjects).
- tools/retouch_blade.py — texture-preserving removal of a grass blade across a face.
- tools/separate_subject.py — lens-like, distance-graded background blur behind a masked subject.

## raw-to-jpeg 3.2.0 — 2026-11-20 13:40 PST

### Changed
- best_shots.py picks per MOMENT (≤20 s, similar composition), not per sighting; focus compared only
  within a burst; numbered contact sheets + `--keep` for a story-first visual review; `--auto` for
  unattended runs. Story rules (mother & young, behaviour, herds, motion, eye contact, rare animals,
  dramatic light) added to the workflow. Fixes all 13 misses on the 2026 Laikipia shoot.

## raw-to-jpeg 3.1.0 — 2026-11-20 12:40 PST

### Added
- `tools/best_shots.py` (stage 0): one best frame per sighting → `<shoot>/Best Images` (RAW + camera JPG,
  `best_shots_log.csv`, review contact sheet), using the approved Laikipia selection rules.
- `--skip-pick` (process an existing Best Images folder) and `--all` (no picking).

### Changed
- Default layout: originals stay in the shoot folder; picks in `Best Images/`, finished JPEGs in `Processed/`.

## raw-to-jpeg 3.0.0 "final" — 2026-11-20 10:22 PST

Rebuilt as a four-stage pipeline that reproduces the approved final of `_U4A0059`
(Laikipia leopard, 2026) end to end.

### Added
- `tools/photo_develop.py` + `tools/calib.json` — house look learned from the photographer's own
  Adobe Camera Raw edit (PV 15.4, Adobe Color), calibrated slider gains + residual look LUT,
  guided-filter highlights/shadows, auto exposure relative to the camera preview (+12 % median),
  crop before develop, detail-aware denoise with dither, lossless PNG output.
- `tools/expert_finish.py` — GrabCut subject mask (box or automatic saliency), calmer background,
  subject dodge with darks protected, local WB for shaded fur, face clarity + eye lift, neutral
  dark markings.
- `tools/upscale_print.py` — 3× print master (largest useful size): defringe, Lanczos in 2× steps,
  luminance-only detail-masked USM, 300 ppi.
- `tools/sign_image.py` — signature bottom-right on copies in `signed/`; signature PNGs kept
  outside the public repo (`--sig-dir` / `RTJ_SIGNATURE_DIR`).
- Per-image `--plan` JSON (exposure, crop, subject, face).
- Mandatory review-before-hand-over step in the workflow.

### Changed
- `tools/raw_to_jpeg.py` is now the pipeline orchestrator (v3).
- Workflow, slash command and README rewritten.
- Requirements: added `opencv-contrib-python-headless`.

### Moved
- v1 tool and Photoshop JSX → `tools/legacy/`.

## raw-to-jpeg 1.x
- rawpy processor with auto-brightness, auto-crop and vivid defaults (see `tools/legacy/`).
