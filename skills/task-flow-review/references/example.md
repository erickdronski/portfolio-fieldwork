# Export a personal festival schedule

All people, captures and product behavior in this exercise are fictional.

## Input

A festival attendee saved three sessions and wants a calendar file containing those three. The workshop has the following observations from a prototype. Replays were made with synthetic event data.

| ID | Setup | Observation |
| --- | --- | --- |
| D1 | Desktop, 1366 × 768, pointer | “My schedule” lists three selected sessions. Clicking “Export calendar” opens a chooser. Choosing “Calendar file” downloads an ICS containing the three session titles. |
| K1 | Same page and selections, keyboard | Tab moves from the last selected session straight to “Festival help.” Reverse Tab goes back to the session. “Export calendar” is visible between them. The tester finds no other export command in this view. |
| M1 | Phone, 390 × 844, touch, simulated temporary service failure | Tap “Export calendar,” then “Calendar file.” The chooser closes and a toast says “Try again.” All three selections disappear. Reopening the chooser now says “Choose at least one session.” |
| M2 | Same phone, service restored | After manually reselecting all three sessions, a second attempt downloads the intended three events. |

The workshop has no screen-reader recording and no count of affected production sessions.

## Worked output

**Task and success.** Start with three saved sessions. Open the export chooser, select Calendar file, then receive an ICS with exactly those three events. D1 demonstrates the successful pointer path. M2 demonstrates successful touch export after reselection.

### 1. Make export reachable from the schedule by keyboard

**Impact.** The tested keyboard path stops before the chooser. The attendee would have to switch input methods to use the path verified in D1.

**Reproduce.** Follow the saved sessions using Tab on desktop. From the third session, press Tab and then Shift+Tab. Focus cycles past the visible export action in both directions (K1).

**Acceptance.** Starting at the final saved session, reach a visibly focused export action using the keyboard. Open and operate the chooser with its documented keys. Finish with an ICS containing the same three sessions. If the chooser is dismissed, confirm that the keyboard can resume from its trigger.

### 2. Preserve selected sessions when an export fails

**Impact.** On the tested phone, a temporary failure costs the attendee the work of rebuilding the schedule. A retry is possible after reselection (M1, M2).

**Reproduce.** With three saved sessions, use the workshop’s failure fixture for one export. Reopen the chooser. It requests new selections even though the attendee just made them.

**Acceptance.** Fail the first export and restore the fixture on the second. The three selections remain visible, the page offers a reachable retry, and one retry produces an ICS containing the same three sessions exactly once.

**Evidence to collect.** With a screen reader, observe whether the error and retry action are announced and where focus lands. Record the device, software and actual announcement. Estimate production incidence separately if the team needs it for planning.
