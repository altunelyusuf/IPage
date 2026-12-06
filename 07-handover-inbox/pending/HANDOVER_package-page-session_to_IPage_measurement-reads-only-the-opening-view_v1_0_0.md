# Hand-over to the IPage session: the page measurement reads only the opening view, and some rules pass for lack of marks

Date: 2026-12-07. From a package session that builds an interactive paper page to the page standard (28 rules, `06-page-measure/measure_page_rules_v1_1_0.py`, markup contract in the same folder).

## What was found

Page version 2.8.0 was measured with the standard's own tool and then reviewed by an independent agent that drove the same page in headless Chromium at eight screen sizes. The tool reported 52 checks passed, 0 failed, 4 declined. The reviewer found, in states the tool never visits: widget panels cut at phone height (368 px lost at 390 x 844), page bars wider than the screen, content cut at 113 and 138 percent text, and the card covering the reading text. All were real faults against rules the tool reported as passing.

## The two weaknesses

1. **The tool reads only the page as it opens.** It does not open other panels, open the detail card, change the text size or change the screen width, and its first rule navigates away from the page, after which state is mutated. A rule such as 25 (content fits the display without scrolling) can pass at the opening panel while other panels are cut.
   The package session worked around this with a driver that opens each panel by its address and calls the standard's own check functions unchanged; it wrote no new checks. That keeps the readings honest only for the panels it visits.
2. **Six rules pass only because the page carries no marks for them.** Rules 8, 9, 19, 22, 26 and 28 report a pass when no element carries the mark they look for (for example no `data-role=disclosure`, no meta-information elements). A pass there says the page is silent, not that it is right. Rule 22 also reads a navigation dot that is a button as not being a link, which the tool cannot tell from a link.

## What this hand-over asks

Nothing is asked to be built from this filing alone. It asks only that this session decide, when it next touches the measurement: whether the tool should (a) report a rule as "not measured" instead of "pass" when nothing is marked, and (b) visit every panel at more than one width, text size and card state, or state in its output that it reads the opening view only.

## Not asked

No file of this repository is edited by this filing; the log row is this session's to write. Nothing in this hand-over concerns a person's data.
