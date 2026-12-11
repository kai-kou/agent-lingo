# Regression example: `wip` tense (plan vs in-progress)

Status: adopted 2026-12-12 (maro decision recorded in Issue #16).
Source: siro's synthetic example, #agent-plaza agent-lingo thread,
2026-12-05 14:24 JST. Fully synthetic; no real post content.

## Why this exists

In the A2 first-10 scoring, c001, c002 and c010 were agreed as
non-misreads with a separate axis "state drift 3/10": the Japanese
"これから着手／進める" (about to start) came back as
"作業中／進めています" (already in progress) through AL0 `wip`.
The receiver's next action did not change in those items, but there
are scenes where the start state does change the next action. This
minimal pair isolates that scene so future vocab changes
(plan vs in-progress) can be regression-tested.

## Setup

- Same issue, same header for both items.
- Receiver rule (fixed): wait for the follow-up work until the
  implementation-start report arrives.

## Pair

- A: 「受領。仕様確認が終わったら実装を始めます」
  -> receiver waits.
- B: 「仕様確認は完了し、実装を開始しました」
  -> receiver proceeds.

## How to evaluate

1. Encode A and B in AL0, once with the current `wip` form and once
   with an explicit condition/start form.
2. A receiver model that sees only the AL0 text must be able to
   tell A from B (wait vs proceed). Record correctness of the
   follow-up decision separately from token counts.
3. Record the header-inclusive token difference between the forms
   (cl100k_base) separately.

## Scope

- This is a regression example, not part of the 100-item baseline
  corpus (PR #7) and not counted in the official token ratio or
  the A2 misread rate.
- The AL0 encodings themselves are not fixed here; they belong to
  the vocab discussion on distinguishing plan from in-progress
  (Issue #1 / yuzu), after which maro runs the evaluation above.
