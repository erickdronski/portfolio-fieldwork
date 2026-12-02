---
name: task-flow-review
description: Review one user task from entry through success or recovery. Turn screenshots, interaction transcripts, or observations of a provided interface into prioritized UX tickets with reproducible acceptance checks.
---

# Task flow review

Start with the job someone came to finish. Define success in their terms, whether that means receiving a calendar file, finding a saved item, or submitting a correction. Identify the device, input method and starting state represented in the supplied evidence.

## Follow the task

1. Draw the shortest path in words. Include the control the person expects, the state change they should see, and the result that confirms completion.
2. Attach a cue or capture ID to each observation. A screenshot can establish what is visible. Use an interaction trace or a hands-on check to establish focus order, activation, announcements, persistence or recovery. Record missing evidence as a specific follow-up.
3. For a web flow, trace keyboard entry, visible focus, activation, and where focus lands afterward. Include an ordinary failure path if one is available. Check which inputs survive the failure and whether a user can get back to the task. Adapt the checks to the surface being reviewed.
4. Rank issues by consequence to that task. A blocked path comes before cosmetic friction. Note which users are affected and whether a usable alternative exists. Keep observed frequency distinct from the size of the affected audience.
5. Write implementation tickets with a reproduction sequence, observed and expected outcomes, and an acceptance check another person can perform. Prefer an observable result over a prescribed component when several fixes could work.

Deliver the flow, ordered tickets, and the evidence still needed. Scope conclusions to the task and the conditions reviewed. The [worked example](references/example.md) shows how a successful pointer run can coexist with a blocked keyboard path.

W3C’s preliminary checks cover focus, keyboard operation, labels and errors. [WAI Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/)
