# Close-out deck — what changed from v8 to v18

v8 was your base: v5 plus the five points you chose from Sławek's comments. Every version since is built on the one
before and passed the full check: no errors, no overflow, nothing loaded from the internet. Your design, the 15 main
slides' content and every constraint stayed as you set them. **Use v18.**

## What a committee member would notice

- **15 main slides.** "Why a library" is now a backup under the project tasks, and its point is said on the tasks'
  last click.
- **Readable from the back of the room.** No label is under 13 px any more (175 words were), and all text on the main
  slides meets projector contrast (three labels didn't).
- **The data-assimilation title no longer overclaims.** It now reads "The data find where the fault is and how much
  it seals; uncertain geology hides it." The old wording ("as long as the geology is known") was contradicted by one
  of Sławek's CO₂ cases.

## What you will notice when presenting

- **Speaker view (S) now exists.** The deck never had one, although every presenting story said S opens it. It opens
  in a second window with:
  - the notes
  - the next slide
  - a timer, and whether you arrived on each slide ahead or behind
  - arrow keys that drive the deck
- **Clicker-safe.** Before, Space and Page Down walked down into the backups. Now they stay on the 15 main slides;
  ↓ opens a slide's backups, and Page Down from a backup returns you to the main line.
- **Timed to ~16 min.** It was ~19 min by the old labels. Every note opens with its duration and when the slide should
  start (e.g. "≈ 1 min · starts at 05:15").
- **Answers ready for questions.** Silent "[If asked …]" cues sit in the notes, and the backups now have real notes.
  The presenting story has a "questions to expect" table pointing to the slide that answers each one.
- **Fallbacks:**
  - `Ideation-Closeout-v18.pdf` has every slide, if the browser fails.
  - `Ideation-Closeout-v18-notes.pdf` is the printable notes, one page per slide, if the second screen fails.

## Fixes found by evaluation (two independent reviews + one committee-view review)

- Data-assimilation numbers are now flagged for Sławek's confirmation in every note that uses them, not only on one
  slide.
- The OPM Flow claim notes that the sealed and no-connection cases give no connections, by design.
- The 3D fault notes give route A's achieved angle (63.9–67.7°), next to the 60° target.
- The toolbox caption is scoped to workflows 3–7 and 9.
- The spoken hand-overs no longer promise something the next slide doesn't show.
- The crossing-faults clicks now match the slide's stages.

## Still open — only you or Sławek can close these

1. **Slide 13 (IC2027)**: what worked, what you would do differently, your advice. The frames are empty on purpose.
2. **Sławek** confirms the data-assimilation numbers. One question for him: the tasks slide shows 200 candidate faults
   but the runs use 100 members — how do they relate?
3. **What changed after the late set-up issues** (prior support, over-confident posteriors), if the committee asks.
4. **The authors line** on the cover (whether Eduardo Barros stays).
5. **LUPRA**: spell it out in the notes if the committee may not know it. I didn't guess.

The version-by-version record with metrics is in the project's `phases/2-build/loop-ledger.md`.
