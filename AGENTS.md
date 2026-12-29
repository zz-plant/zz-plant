# Agent Guide: zz-plant Profile Repo

This repository renders the GitHub profile README for the user **zz-plant** (Kanav Jain). `README.md` at the repo root is the profile; there is no application code here.

## Layout

- `README.md` — the profile itself.
- `docs/assets/` — every image the profile references, and nothing else. (It once held a `zz-plant-*` set of social/OG cards described as serving the portfolio sites; none of those sites used them — each serves its own OG image — and they were a mock project-index card, not a capture. Removed 2026-09-01.)

## Rules

1. **Assets must live in this repo.** Several of the projects the profile describes (`blog`, `kanav-net`, the `nextconsensus-*` repos) are private. Referencing an image from a private repo's raw URL renders a broken image for every visitor. Copy the asset into `docs/assets/` instead.

2. **Only link repos that are public.** Before adding a repo link, confirm visibility:
   ```
   gh repo list zz-plant --limit 100 --json name,isPrivate
   ```
   Private work belongs in the profile as a described project with a link to its live site, not as a repo link that 404s.

3. **Numbers in the profile must be re-checked, not carried forward.** Preset counts and tool counts drift as the projects ship. Verify against the live surface or the source repo before editing a line that contains one.

   A count of output is not a description. "More than 180 essays" said how much was written, not what the essays are, and it left on 2026-11-17. Keep a number when another party recorded it (calls carried, hospitals served) or when it sizes something a visitor would use (a preset catalog, a conformance suite). Do not count essays, standards, tools, repos or commits as a reason to look.

4. **Captures show real software.** Screenshots and clips are recorded from the running app or the live site. Do not substitute abstract title-card animations — they demonstrate nothing.

5. **NextConsensus copy is governed elsewhere.** Load the `nextconsensus-public-surface-audit` skill before changing the NextConsensus section. "Forecast" is the canonical, authorized verb; "predict", "early warning", and capability-tier words like "calibrated" or "proven" are banned on public surfaces.

6. **No application source code.** This stays a profile and asset repo.

7. **Three projects get a section; the rest get a line.** The profile leads with Stims, Ambit and NextConsensus, each with a capture. Everything else sits under "Other projects" as one line, and the smaller tools as linked names. Fourteen sections of equal weight read as volume. To feature a different project, swap it with one of the three; do not add a fourth section.

## Regenerating captures

Where a project's own repo publishes a current capture, copy it rather than re-recording: `ambit.gif` is ambit's `docs/assets/capability-graph-demo.gif` and `stims.webp` is stims' `docs/assets/clips/stims-workflow.mp4` at 2× speed. The NextConsensus image is forecast FF-001 (1280×800 viewport, captured at 1.6×, cropped above the timeline, whose "days left" line goes out of date the next day), with three numbered marks explained in the caption under it. A forecast page stays true until its deadline, July 31, 2027; the home page changes too often to picture. Retake it when FF-001 resolves.

If a listed project is promoted to a section, its capture comes from the same kind of source: whether's `docs/assets/screens/weekly-brief-*.png`, refract's `apps/docs/docs/assets/refract-ui-diff.png`, and a home-page screenshot as above for The Crumple Zone and Ethotechnics.

Homebrew's ffmpeg has no WebP encoder, so animated WebP goes through frames and `img2webp`:

```
ffmpeg -i stims-workflow.mp4 -vf "setpts=0.5*PTS,fps=12,scale=720:-2:flags=lanczos" f%03d.png
img2webp -loop 0 -lossy -q 65 -m 6 -d 83 f*.png -o stims.webp
```

New clips are recorded with Playwright against the live sites, then encoded with a two-pass ffmpeg palette:

```
ffmpeg -framerate 9 -i f%03d.png -vf "scale=720:-2:flags=lanczos,palettegen=max_colors=128:stats_mode=diff" pal.png
ffmpeg -framerate 9 -i f%03d.png -i pal.png -lavfi "scale=720:-2:flags=lanczos [x]; [x][1:v] paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -loop 0 out.gif
```

Keep each asset under ~3.5MB; GitHub proxies README images and large GIFs stall the page.
