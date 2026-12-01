# Build ledger: a longer description behind each chart (25 November to 1 December 2026)

Branch `feature/chart-help`, off `develop` at afc4d57. It changes what the charts page shows, not how a
firm or a person reckons, so no town's record changes.

## His words

- "I'm wondering if we may need more in-depth descriptions for each one of the charts. so it explains in
  detail what this chart is actually showing. ... Example is firms by need What is invented needs?"
- "keep their lines the same that they are and have a question mark icon with the longer description on
  that if you roll over it"
- "can you do all of the question mark descriptions for all of the dashboard HTML file."
- On the thesis folder, 1 December: "we need to put the thesis directory into GitIgnore. Because the thesis
  gets written by the resources that we actually create." Then: "Yes Get it to main".

## What was built

- `engine/charthelp.py`: the longer description of every chart, written from the code. Some sentences
  depend on the world and the dials the town ran with.
- `engine/dashboard.py`: each chart's title has a "?" beside it. The description opens while the pointer
  rests on it, on a tap, or from the keyboard; Escape or a tap elsewhere closes it. The short line under
  each title is unchanged.
- The README says the code makes the source data only; the thesis and its town pages are on Google Drive.
  `docs/thesis/` is git-ignored.

## Rulings

- Ruling: sentences about owning, letting or side hustles appear only on RTR world pages ; a WEF world page
  must not name the RTR world (`tests/test_worlds.py`), and those things do not happen in the WEF world ;
  cost if wrong: a WEF reader is not told what the RTR world does, which the thesis covers anyway.
- Ruling: the pinned WEF charts page (`tests/expected/wef-seed9-dashboard.html`) was made again ; the "?"
  descriptions change every charts page by design. Before remaking it, the new page was compared with the
  old one with the descriptions taken out: the only other differences were the styles and script for the
  "?" and the run's folder name ; cost if wrong: a change to the WEF page slipped in with the remake. The
  town view's pin is unchanged and still passes.
- Ruling: sentences that could not be confirmed in the code were taken out rather than kept ; the
  description must not claim what the model does from memory ; cost if wrong: a description says less than
  it could.

## Checks

- Five new tests in `tests/test_dashboard.py`, watched failing first (4 failed), then passing.
- The first full run on 1 December failed 2: the WEF page pin, and a WEF page naming the RTR world. Both
  fixed as above.
- Full tests on the tree committed: 1,313 passed, 1 deselected (the Ctrl+C test, which needs a keyboard).
- All 200 single towns' charts pages were rebuilt with the descriptions (25 November), before the
  RTR-only wording was split out; they are on Google Drive, not in git.
