# Project-wide prohibition seeds

These entries seed each new phase's `_dont-do.md` on `code-dev phase start`.

- Never invent a number: every parameter, coefficient and data point is traceable to a cited source (paper, table,
  page) or to a computation in proto/ that cites its inputs. Anything unverified is marked UNVERIFIED.
- Never fabricate scientific results. Label synthetic or placeholder data as synthetic.
- Never modify the basis decks (basis/ is read-only, SHA256SUMS) or the delivered PH-Flash files in C:\manipulation\delivered.
- Never modify the July OPM checkout (/home/arturcastiel/projects/opm/opm-common) or push to any OPM repo from this
  project; opm-common-master is a read-only reference.
- Never name persons for runs or results on slides (v35–v36 rule: the WinProp runs are referred to neutrally).
- Never invent TNO brand assets; reuse the PH-Flash v34 theme only.
- Never load confidential data or decks into public CDNs, repos or third-party services.
- Never close a gate without Artur's sign-off; reviews are advisory only.
