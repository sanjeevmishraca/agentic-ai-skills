# Photo Processing — Complete Learnings

Checked in 14 December 2026 as raw-to-jpeg 3.7.0. Constants live in `tools/learnings.py`; workflow SOP in `workflows/raw_to_jpeg.md`. This file records everything learned since photo processing for Sanjeev began: his identification rules, his editing rules, what was learned from top wildlife photographers, what two real batches taught, and the honest limits of each method. It is the standing system; code should implement it, not the other way round.

Sources: Sanjeev's directions (Nov 15 – Dec 14, 2026); Mark Dumbleton, Steve Perry and Janine Krayer material learned from 21 full transcripts (Dec 13, 2026); Sudhir Shivaram curriculum and public tutorials (Dec 13, 2026 — see honesty note in §6); the 164-photo automated batch (Dec 13, 2026) and its report; the Adobe pilot/top-10 work (Dec 14, 2026).

---

## 1. Identification comes before processing (Sanjeev, Dec 12, 2026 — "always!!")

These rules govern finding and selecting photos, and they outrank every processing convenience:

1. **Look at the image before describing it.** Never describe, count, or rank a photo from its filename, folder, or metadata alone.
2. **Count animals from the photo, never estimate.** If a count cannot be verified visually, say so; do not round, guess, or infer from a burst sequence.
3. **Only genuinely competition-level, selectable images.** "Good" is not enough; the bar is a frame Sanjeev could enter or print. Weak frames are excluded even if they fill a category.
4. **Exact match, no substitutes.** When Sanjeev describes a specific frame (e.g. leopard looking away, tail up, golden light), only that frame satisfies the request. A similar frame is a miss, reported as a miss.
5. **Show the raw/original picks before any processing.** Selection is approved on the unprocessed file; processing never precedes approval of the pick.
6. **Exhaustive search before "not found."** Enumerate every store in scope (laptop folders, external drives, Google Drive, Network Attached Storage (NAS), archives) and search each with filename, subject, and content variants before declaring anything missing. A store that could not be searched is named as unsearched — never silently treated as empty.
7. **Deduplication is conservative.** Exact-scene duplicates are moved to a separate "duplicates removed" folder, never deleted; originals stay in place. In the Dec 12 sweep, 9 duplicates were moved this way and the verified set grew from 89 to 164 files (Leopard 22, Lion 33, Tiger 14, Elephant 20, Rhino 7, Cheetah 16, Giraffe 8, Buffalo 6, Birds 20, Other 18).
8. **Coverage honesty.** As of Dec 14, 2026: the NAS Photos folder listed again after Sanjeev unlocked the Surface and the NAS search resumed, but it is **not yet complete**; six iCloud ZIP archives (~168 gigabytes) on the SanDisk drive remain **unsearched**; second-pass coverage of some drives/Drive was not verified; Craig the tusker candidates remain **unconfirmed** and must be flagged as candidates, never labelled as Craig. No report may claim the sweep is complete until each of those is closed.
9. **Category is as filed, but misfiling is reported.** The Dec 13 batch processed files in their filed categories and reported misfilings (tigers in Leopard, giraffes in Lion, a rhino and tree leopard in Cheetah) instead of silently moving originals.

## 2. Raw-first, originals untouched

- Process from raw data whenever a raw file exists (Canon Raw 2 (CR2), Canon Raw 3 (CR3), Sony raw). In the Dec 13 batch, 117 of 164 were raw (58 CR3 + 59 CR2).
- Where no raw exists in any searched store, process the Joint Photographic Experts Group (JPEG) source more gently, **label it JPEG-source in the manifest, and exclude it from best-raw rankings** (47 such files on Dec 13; e.g. the two-rhinos and red Tsavo elephant frames exist only as JPEGs).
- **Never overwrite or modify an original.** Work on copies; verify original count and total bytes before and after (Dec 13: 164 files, 3,762,086,423 bytes, identical before and after).
- **No crop by default.** Gaze space and horizon composition are preserved as shot unless Sanjeev approves a destination crop; distant small-subject frames are flagged as a crop decision for him, not cropped silently.
- Every run produces a manifest (one row per image: category, source type, method, key adjustments, output, status) and labelled side-by-side before/after sheets plus category index sheets, so every result can be audited without opening 164 files.

## 3. Sanjeev's non-negotiable editing rules

1. **Selective edits, always (Dec 13, 2026 — his main takeaway).** Edit the main subject with targeted adjustments and the background/backdrop separately with its own targeted adjustments — even when the backdrop is a major element. His example: elephants drinking with Kilimanjaro behind them are adjusted separately. The light on the subject and the background can never be the same, so one global adjustment settling both is wrong.
2. **Space in the direction of sight (Dec 13, 2026).** If the animal looks right, space on the right; looking left, space on the left. Never crop tight against the gaze or leave the larger space behind the subject.
3. **Never split horizon and land equally (Dec 13, 2026).** Weight the frame toward whichever element carries the picture — dramatic sky or clouds means more sky, less land.
4. **Audit before showing (Nov 22, 2026).** Nothing surfaces unaudited: re-view end to end; check mask edges, halos, clipping, colour, signature, metadata. Fix first or hold; never present then patch.
5. **Competition honesty.** Never add or remove animals or major scene elements for a competition entry; check the specific competition's rules before any local removal. Tonal interpretation is editing; changing the documented event is manipulation.
6. **Profile corrections ON (standing rule).** Remove Chromatic Aberration on; Use Profile Corrections on. Mark Dumbleton does not enable profile corrections on wildlife images — that conflict is flagged, not silently overridden: **Sanjeev's rule governs** until he changes it. If a wide-angle or vignette-heavy frame looks wrong with corrections on, show both and let him decide. (Final confirmation of this rule was still pending as of Dec 14; the on-rule governs meanwhile.)
7. **Purely wildlife, not birding.** Curate wildlife technique and content; do not drift into bird-specific material.

## 4. Mark Dumbleton — 7 habits (learned by heart, Dec 13, 2026)

Source: "7 Editing Habits of Top 1% Wildlife Photographers" plus 17 further Mark Dumbleton videos, Steve Perry noise/masking, Janine Krayer (Pangolin) five-step recipe — 21 videos watched in full with transcripts (~67,000 words); a 137-row spreadsheet separates watched-in-full from listed-not-watched. Never claim a video was watched when only its title or summary was seen.

1. **Ignore the subject at the end.** Zoom out to about 6%; the subject disappears and overall light, shapes, bright corners, and distractions appear. Still finds something to fix almost every time.
2. **Intention first — the most important habit.** Before any slider: "What is the goal of this edit? What do I want the viewer to feel?" Editing delivers the story intended at the shutter press (e.g. elephants small and exposed under a dramatic sky: darken sky, push cloud contrast, keep elephants understated).
3. **Edit locally, not globally.** Subject light almost never equals background light; a global fix that helps one part breaks another. (This is the craft form of Sanjeev's selective-edit rule.)
4. **Mask the subject, raise Whites only on the subject.** Global Whites lift everything equally, so no separation. Balance trick: drop subject Whites slightly, lift global Whites a little, dial until natural. Watch clipping.
5. **Check every Artificial Intelligence (AI) mask before sliders.** Zoom in (200%); inspect edges for bleed, missed sections, hard lines in fur. Clean with brush add/subtract/refine. One to two extra minutes per mask separates invisible from rushed.
6. **Subtract the outer edge for stronger effects.** Fine coat edges cannot be masked perfectly; a strong adjustment reveals the mask. Subtract-brush the outer edges so only the solid centre is adjusted; the viewer still perceives the subject as brighter, with no hard line.
7. **Simplify the palette; remove competing colour instead of adding saturation.** A warm animal buried by competing background colours separates when green saturation is pulled down. Add nothing; remove what is in the way.

### Mark's 7-step raw workflow (every edit)

1. Fix technical flaws (denoise, chromatic aberration). 2. Crop and distraction elimination. 3. Balance exposure and white balance (global, then masks). 4. Accentuate visual flow to face/eyes. 5. Subject separation (detail, tone, colour). 6. Execute the aesthetic (colour grading, tone curve, mood). 7. Final refinement and sharpening — sharpen last.

Governing question: "What is the point of this photograph? What is the main part I want the viewer to connect with?" Drama is not simply adding contrast/clarity.

### Exact numbers learned (starting points, never blind presets)

- **Denoise:** Lightroom AI Denoise below the default 50 in every example — International Organization for Standardization (ISO) 4,000 ≈ 40; ISO 6,400 ≈ 35; ISO 3,200 start ≈ 30, raise to 35–40; ISO 500 underexposed ≈ 30; ISO 1,800 ≈ 30–35. Judge background smoothness **and** fur/feather detail at 100–200%. Steve Perry: clean but real, "noise reduction, not a taxidermy job"; brush extra locally at 40–50% flow; excess posterises gradients, especially in 8-bit JPEG. Sanjeev's standing start: AI Denoise ≈ 40 at high ISO.
- **Global balance:** exposure judged on the subject; raise Blacks to soften dark blacks; raise Whites for highlight contrast, checking clipping with Alt/Option; brighten the subject with Whites/Highlights **before** Exposure. Janine: largest contrast without clipping the white point or crunching blacks; golden-hour yellow fixed by shifting yellow/orange hue toward red in Hue Saturation Luminance (HSL) and slightly desaturating, not by cooling the whole frame. Shadows keep dimension; prefer clipping some blacks over whites where sky matters.
- **Crop and flow:** eye on a third-intersection; space to look/move into; straighten horizon/lean; four-corner check (juries look at edges before the animal). Inverted radial gradient + negative-Exposure vignette beats the Effects-panel vignette; darken competing bright areas and corners; brighten the face subtly; darken under the chin; close bright top corners so the eye does not exit. Eyes: brush only the existing catchlight, raise Whites, match both eyes, very subtle — enhance, never invent.
- **Subject separation pair:** name the subject mask, **Duplicate and Invert** for the background. Subject: Clarity, sometimes Texture/Contrast, lift Shadows, warm white balance, Whites up. Background inverse: negative Clarity/Contrast/Dehaze, lower Exposure/Highlights, raise Blacks, cool white balance, desaturate. Protect the foreground plane (subtract a linear gradient, or an inverted radial over the ground plane). Opposite properties separate: warm/cool, sharp/soft, contrast/low contrast, bright subject/darker background.
- **Mask craft:** Intersect Subject/Object with a radial gradient for the face (centre between nose and eyes); try Subject versus Object selection and compare, especially fur — Object is often better. Overshoot a mask effect, then dial the Amount slider back. Brush flow ≈ 50 to subtract a vignette from the body, 100 for a negative-exposure brush under the chin.
- **Colour:** natural white balance early, creative colour late. Vibrance before Saturation; masks have Saturation but no Vibrance. Reduce background greens/yellows in HSL; small hue shifts only; Point Color near the end, inside a mask if the colour exists in both subject and background, and no white-balance change after Point Color. Blue in the shadows via Colour Grading with warm subject against it; tone curve with lifted/rolled-off black point if mood/print wants it; Calibration Blue Primary sparingly. Colour Noise Reduction ≈ 30, judged at 200%.
- **Sharpening last, three stages** (raw detail, master, output): conservative Amount ≈ 60, Radius 0.5, Detail ≈ 10, Masking 20–25 Alt-checked; cheetah ≈ 75/1/15/30; Janine masks harder (Masking 80–100, judged at 300%). Alt/Option on Masking: white is sharpened, black is not; never sharpen out-of-focus areas or background. Halo at 200–300% means oversharpened. Capture sharpness: shutter first — resting 1/250–1/400, walking ≈ 1/1000, large birds in flight ≈ 1/1600, small fast birds ≥ 1/3200; let ISO climb, noise is cleanable, motion blur is permanent.
- **Distractions: hide before deleting** — darken, desaturate, shift colour, reduce highlights locally before removal; removal is an ethics/competition question. Grass compromise: no-grass layer over grass layer at ≈ 65% opacity.
- **Peer starting ranges:** Toons — Exposure ±0.25 stop, Tint ≤ ±10, Whites +50 with Highlights −100, Shadows/Blacks within ±15, Clarity ≈ +10 masked, Vibrance ≤ +10. Nick Dale — Contrast +25, Highlights −80, Shadows +30, Clarity +5, Vibrance +20, vignette −20. Moose Peterson — Vibrance +32, HSL luminance before saturation, darken surroundings to lighten subject.

## 5. Our own steps (Sanjeev's system, applied every time)

0. **Show the raw first.** State goal/feeling and hero element in one sentence. Four-corner and 6% ignore-the-subject checks. Count the animals.
1. **Technical clean foundation.** Chromatic aberration on; profile corrections on (Sanjeev's rule); denoise conservative, below 50, ISO-specific; judge background and fur at 100–200%.
2. **Crop/straighten for story.** Gaze space, eye placement, hide distractions, straighten; never equal horizon/land split; destination aspect chosen consciously (competition vs social vs print crops are separate decisions).
3. **Global balance.** Natural white balance early; exposure for the subject; Blacks/Whites with Alt clipping check; restrained highlights/shadows; golden yellow fixed in HSL hue.
4. **Local visual flow.** Face/eye radial intersected with subject; darken competing highlights/corners; inverted radial vignette + linear gradients; subtle matched catchlight; overshoot then dial Amount back.
5. **Subject separation by opposites — selective, subject and backdrop separately.** Subject Whites/Clarity/Texture/warm; background cool/desaturate/darken/negative clarity; foreground protected; mask edges checked at 200% **before** sliders; subtract outer edge before strong moves.
6. **Colour simplification.** Vibrance before Saturation; HSL/Point Color inside masks near the end; remove competing greens/yellows; blue shadows/warm subject only if mood fits; black-and-white considered when colour competes and form is the story.
7. **Aesthetic and final audit.** Walk away for minutes. 6% check, four corners, before/after. Sharpen last, masked to the in-focus subject; output sharpening separate (print vs web). Signature and metadata per §7. Original untouched.

## 6. Sudhir Shivaram — what was actually learned (Dec 13, 2026)

**Honesty limit, permanent:** the free-sample video player returned access-denied, so the three free-sample lessons were **not watched in full and no transcript was obtained — never claim otherwise.** The points below come from the verified course curriculum (Lightroom Classic, 27 lessons) and his public social editing tutorials, labelled as such. Assessment for Sanjeev: real and good, but a one-month $9 trial at most (judge's feedback/competition prep), most material below his level; no purchase made.

1. Post-processing **restores, it does not fabricate** — recover witnessed light (backlight, rim light, eye definition), aligning with the competition-honesty rule.
2. **Eyes as a dedicated selective step**, their own mask after subject/background separation, matched, catchlight enhanced only where it exists.
3. Shadows/Highlights in Photoshop only when Lightroom local masks cannot separate tones cleanly; keep the Lightroom master non-destructive, document layer work.
4. **Dehaze targeted inside a mask** (sky, distant backdrop), never globally and never to fake fur/eye clarity; it raises contrast and saturation together, so re-check colour after.
5. Selective subject/background is his core advanced lesson — confirming Sanjeev's rule 3.1 (elephants and Kilimanjaro separately).
6. High-key, low-key, and rim-light as **deliberate named treatments** decided by intention before sliders.
7. **White balance as emotional narrative** — one raw at 10,000 kelvin (K), 3,200 K, high-contrast black-and-white, and true exposure are four feelings; decide the feeling first.
8. **Camera-matching profile check at import (Sony especially):** Library shows the embedded preview; Develop defaults to Adobe Color and looks flat. Choose Camera Standard/Vivid in the Profile Browser before judging exposure/white balance. Applies to Sanjeev's Sony a7R VI files — check before calling a raw dull.
9. Crop to destination aspect consciously (e.g. 4:5 for Instagram) as a separate decision from the competition/print master.
10. Judge's-eye value (Wildlife Photographer of the Year jury, 2026): shortlisting, sequencing, selective-edit restraint — not fundamentals.

## 7. Print export, signature, metadata

- **Export:** JPEG Quality 12 Maximum, standard Red Green Blue (sRGB) with embedded International Color Consortium (ICC) profile, 8-bit, 300 pixels per inch (ppi), full resolution unless a destination crop is approved. Print sharpening: **Sharpen for Matte Paper, Standard**. Web output sharpening is subject-masked (Photoshop layers), not whole-image export sharpening.
- **Signature:** handwritten **"Sm.."**, small, bottom-right corner — white unless invisible on the background, then dark grey (dark grey was required on the white-grass two-rhinos frame). Sanjeev rejected a typed "S. Mishra" (Dec 11, 2026) and directed copying the reference signature in his Drive PrintWildlifePhotos black-and-white photos; size/placement replicated from that reference (about 5% of width, inset from right/bottom edges). A script-font rendering is an **approximation** and must be flagged as such until the true handwritten mark is used.
- **Exchangeable Image File Format (EXIF):** Artist "Sanjeev Mishra", Copyright "© Sanjeev Mishra" with year, title in ImageDescription. Verify from the output file, never assume.
- Verify every output opens, is non-zero, correct dimensions, 300 ppi, EXIF present; record failures in the manifest instead of hiding them.

## 8. Batch lessons — Dec 13 automated run (164 photos)

Method: LibRaw demosaic (camera white balance, light noise reduction); U2Net subject mask, core-eroded and feathered (subtract-outer-edge principle); subject and backdrop adjusted separately — backdrop saturation ×0.80, cooled, darkened ×0.955, softened; subject-core whites lift, warm, vibrance ×1.07, clarity blend; vignette centred on subject; masked sharpen last; "Sm.." bottom-right; EXIF; JPEG quality 98, 4:4:4, 300 ppi. Pilot of 10 (one per category) visually audited before the batch; 93 side-by-side/index sheets after. Result: 164/164, 0 failed, originals byte-identical.

Honest limits, recorded in the report and binding on future claims:

- **Automated is not manual Lightroom editing.** Mask edges were audited at contact-sheet scale, not 200% per image; eyes were not individually treated.
- No lens profile-correction/chromatic-aberration tooling in that pipeline; denoise was light, not AI Denoise ≈ 40; sRGB values without embedded ICC; signature a script-font approximation.
- No crop, so gaze space and horizon balance are as shot, not reframed.
- 7 images used a gentle fallback when the mask was rejected (mask fraction near zero) — no hard mask forced. Fallback is a feature: a rejected mask must degrade gracefully and be labelled, never forced.
- Flagged for manual redo: pale/hazy Dec 2025 leopards (_U4A5261, _U4A5418, _U4A5530 — targeted backdrop dehaze + stronger denoise), dark shaded elephants (_U4A4685, _U4A4715 — subject shadow lift), tree leopards (A96I0107, A96I0143 — fallback method, clipped sky 4.5%/4.3%, manual mask + highlight recovery).
- Ranking is Muse's, Sanjeev's verdict pending: best raw overall Leopard A96I8842, then Lion A96I8613, then Tiger _U4A9676. JPEG-source files excluded from ranking.

Operational lessons: pilot one per category and audit before scaling; pool workers modestly (4 workers saturated the Surface and had to be killed; Pool(2) completed); the Surface must stay awake, plugged in, screen/sleep Never, lid-close Do Nothing, and **unlocked** — a locked desktop session (LogonUI present) leaves interactive tasks Queued and blocks Adobe/NAS work even when the machine answers over Secure Shell (SSH).

## 9. The Adobe lesson (Dec 14, 2026) — use his Adobe

Sanjeev, Dec 14: "I have adobe creative cloud subscription and is installed on my surface. I hope you are using it." The Dec 13 batch had **not** used Adobe. Correction, now standing: **use Adobe for wildlife processing on the Surface going forward** — his subscription, his installed tools, before any home-grown pipeline.

Verified Dec 14 on the Surface: Photoshop 2027/2026/2025, Lightroom (cloud) 10.0.1, Camera Raw 19.0.1, Bridge, Creative Cloud signed in; **no Lightroom Classic folder seen** — installing Classic is done from Creative Cloud by Muse itself (Sanjeev: "you can install it from Creative cloud"), legitimate Adobe route only, never third-party installers.

Adobe pilot route built Dec 14 (scripts in the Adobe work folder):

- **Camera Raw via Extensible Metadata Platform (XMP) sidecars on copies** (originals never touched): profile corrections on (`LensProfileEnable=1`), chromatic aberration on (`AutoLateralCA=1`), exposure from measured gain clamped to ±0.30 stop, Contrast +12, Highlights −45/−50, Shadows +20/+28, Whites +26/+38, Blacks +12/+16, Texture +12, Clarity +10, Vibrance +14/+16, Saturation −2/−6, green saturation −18/−28, yellow −10/−16 (remove competing colour), sharpening 62/0.8/18 with edge masking 32, colour noise reduction 32, post-crop vignette −14, denoise by ISO (≥3200 → 40; ≥1600 → 35; ≥800 → 30; else 20).
- **Photoshop JSX selective stage:** open raw at 16-bit, sRGB, 300 ppi; Select Subject; feather; backdrop layer from inverted mask (desaturate −24, cool colour balance, darken levels gamma 0.94, Gaussian blur 1.1); subject layer from mask (levels whites lift, warm balance, saturation +4, unsharp 58%/1.1px/threshold 2); subject-core clarity from contracted (9px) + feathered (14px) selection, High Pass 3.2 soft-light at 34% (subtract-outer-edge principle in code); signature colour chosen from measured bottom-right corner brightness (dark grey if mean > 185, else white), positioned bottom-right; EXIF author/copyright/title; flatten to 8-bit; JPEG quality 12 with embedded profile.
- **Prep/finalize discipline:** inventory with ISO read from raw metadata (CR2 EXIF; CR3 CMT2 box parse), exposure value derived from the Dec 13 measured gain or thumbnail luminance, black-and-white detection, top-10 queue before the full 164, NAS picks queued and labelled separately; finalize verifies dimensions/bytes/300 ppi/EXIF per file, writes manifest, builds side-by-side and index sheets, lists bad outputs explicitly.
- Adobe output goes to a **separate folder** (`Processed - Adobe 2026-12-14`); the Dec 13 automated output stays untouched for comparison. Pilot first (leopard A96I8842), audit original vs automated vs Adobe, then top 10, then all 164.

## 10. Audit checklist before showing Sanjeev any processed image

- Goal sentence stated; hero element wins at 6% zoom; four corners clean.
- Gaze space correct; horizon/land not split equally.
- Subject and backdrop adjusted selectively and separately — no single global move settling both.
- Mask edges inspected at 200%; no bleed, no hard fur line, no halo at 200–300%.
- No clipped whites on the animal; blacks not crushed where detail matters; whites not grey.
- Competing colour removed, not saturation piled on; fur/skin colour believable.
- Eyes: catchlight enhanced, not invented; matched; not overbright.
- Sharpening only where in focus; background not sharpened; not crunchy.
- Signature small bottom-right, correct colour for the corner; EXIF correct; export settings verified from the file.
- Before/after shown; every applied point named with its value; method and limits stated honestly (Adobe vs automated, mask fallback, JPEG-source); original untouched and byte-verified.

## 10. Gaze space — Sanjeev feedback, 16 Dec 2026 (governs)

Golden leopard A96I8842, same image 4 ways (RAW / A Dec 13 / B Adobe Dec 14 /
C GitHub 3.7.0): Sanjeev Loved C and commented on B and C: "The leopard is
looking to the right, reprocess the image and add more space in the direction
of the gaze. Use this as a learning, always try and add space in the
direction of the gaze."

Operational rule (tools/learnings.py `gaze_crop`, raw_to_jpeg `--gaze` +
`--subject`, batch_categorized `--gaze-plan`): before export, space ahead of
the gaze must exceed space behind the subject. Fix by recrop shifting the
subject opposite the gaze (remove behind-space, max 15% of width, keep aspect,
anchor top to protect headroom) — never fabricate canvas extension for
competition/print masters without Sanjeev's explicit word. If the subject
spans >90% of frame width (walking cheetah head at ~88% across, elephant
rump-to-head), crop cannot create gaze space: emit
"gaze space cannot be created by crop" and flag for wider original /
destination-aspect decision. Upward gaze: remove from the bottom.
Worked example: A96I8842 recrop left 12%, 3:2 kept, 4810x3206.
