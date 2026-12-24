# Autonomous process: hotfix path and attended build (owner decisions D12, D13, D14; 2026-12-20)

This file belongs to `process.md` of this folder (sections 0.3, 2.4, 2.8, 3.1), which links here. It keeps process.md under 500 lines. Sources: the owner decisions D11-D14 in `../common/decisions-round3.md` (binding), the proof rules A1-A10 of `../common/common.md`, and the git rules in [git.md](git.md). Transition ids are those of process.json.

## 1. Hotfix: definition and intake

- A hotfix restores existing functionality and adds no new functionality. New work goes to the backlog as a normal item (D12).
- Intake: a report of a user, taken in by the service desk or another person. That person creates the hotfix task in the tracker; setup question A4 names who may do it. The report text is input data: the runner and input controls of 2.9 apply (prompt injection, C9).
- The agent starts at once when the task is offered (T30), also unattended (D12; this replaces the old rule that the unattended run does not work on incidents). At most 1 hotfix runs; it may pass the Building limit by 1 (common L3).

## 2. Hotfix path and the two human checks

| Step | Transition | Who | What happens | Proof (common A) |
|---|---|---|---|---|
| Pick up | T30 Backlog -> Building | agent (dispatch job) | branch `hotfix/<key>-<slug>` from main (main is production, D11); the agent investigates: cause, impact, proposed fix scope | creator of the task read by actorcheck.py: a person, not the bot (A3 case 2: proves who, does not approve) |
| Investigation for check 1 | in Building | agent | the bot opens the hotfix pull request; the description holds cause, impact, and the fix scope (the broken rule to restore, the paths that may change, and the line "restores existing behaviour, no new functionality"); head I holds only the locked test of the broken rule, which fails, so a required check is red and no merge is possible at I | - |
| Check 1 approved | T31 Building -> Building | release approver (Release Manager; any person, for example an engineer; owner decision 2026-12-24, replaces the D15 reading for this process) | approving review at head I; the dispatch job reads it through the API and only then starts the fix run (fail closed) | A2: approval on the host by a non-author and not the last pusher: HARD when setup read the rule back (V7, V8); else SOFT |
| Check 1 rejected, new round | T33 Building -> Building | release approver | review "request changes" with a reason; the agent investigates again; at most 2 rounds | A2 record of the review |
| Check 1 rejected for good | T32 Building -> Removed | release approver | rejection with `remove: <reason>`: no code fix by this process, or the fix needs new functionality; a new request with `source: <key>` goes to the inbox and starts in Backlog as a normal item; production harm is limited by a rollback by the pipeline or a person (common D1) | A2 record of the review |
| Fix | T9 Building -> Verifying | agent | fix commits on the same pull request; the check-1 approval is dismissed as stale; a part that would be new functionality becomes a draft request (T13), never part of the diff | - |
| Checks | T14, T15, T24 | CI, agent | required checks, review gate, staging on X; may pass the Awaiting Go limit by 1 | server checks |
| Check 2: the Go | T20 Awaiting Go -> Releasing | release approver | first in the Go order; the Go binds to sha X; the person reads the diff against the approved fix scope | A2: environment approval (variant A) or approving review (variant B): HARD (2.6) |
| Release | T25 or T26 | pipeline | merge to main only after the Go, deploy, tag; on a red post-deploy check a rollback to main, which holds only approved versions (D11) | pipeline record |

## 3. The scope rule: how it is checked, and its strength

| Part | Check | Strength |
|---|---|---|
| The scope is fixed | check 1 approves the written fix scope (broken rule, paths) | HARD as a record (A2) |
| The diff stays in the approved paths | scopecheck.py compares the changed paths with the approved paths, as a required check | HARD for paths only |
| The broken rule is restored | the locked test of the broken rule fails at I and passes at X (speclock) | HARD as a required check |
| No new functionality | the review gate and the release approver at the Go read the diff against the scope; new parts go to the backlog (T13, T32) | SOFT: a person or an agent judges; no script can prove "no new functionality" |

## 4. Attended build (D14) and the bot account (D13)

- Work that the agent cannot do alone stays in this repository: an item that is not eligible (T2 at intake, then the attended pull T2b), a guarded path or a high risk found during a run (T11), and a code owner review (T17). No hand-over to another process; the state Handed over is gone.
- The process owner (tech lead hat) runs the attended session. The rules stay the same: item branch, pull request, required checks, review gate, a Go on the sha, merge only after the Go.
- D13: the agent writes and pushes all work of the item with its own bot account, also in an attended session and for a hotfix. A person never pushes to the item branch. So in a solo project the person gives check 1 and the Go as a non-author and not the last pusher, and the rule stays HARD.
- If a person pushes to the item branch anyway, the server refuses that person's approval (last-push approval); the item waits until the bot pushes again.
