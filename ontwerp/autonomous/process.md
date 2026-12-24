# Autonomous delivery: a person only at intake and at the last check before production

Process id: `autonomous`. Machine model: `process.json` (same folder; layers 2 and 3; processcheck.py --repo: 0 errors, 0 warnings). Date: 2026-12-19. Revised after validation.md; each change is marked "VAL-FIX: F-xx" (F-xx = finding Vxx). Tested in test-report.md (31 scenarios, 18 walk-through cases); each change of the test is marked "TEST-FIX: <case id>", and a default that the owner may change is marked "DEFAULT".
Rule tags: `[Sn]` = a source of the list at the end. `DESIGN: <reason>` = a decision of the plugin design. `ALIGN: <rule>` = a change that follows `../common/common.md` (rules A-L). Term changes in the whole file (ALIGN: B9, G3, G7, H): the old skill "autonomy review" is `work-process:cycle` (mode review); scripts live in `.claude/hooks/` and `.dev-flow/`, not in `.work-process/`; the old No-go comment word "drop" is `remove:`; the Files mode line is `**Board:** <state>`. No rule is built on a claim that the research marks UNVERIFIED.

## Layer 0: the shared front (ALIGN: handover, 2026-12-19)

This process uses the backlog process and the hand-over of the 5 work processes unchanged. The reference is ../common/backlog-process.md (request to ready), ../common/handover.md (the one transition "Ready for development", id handover-ready), and ../common/roles.md (the role catalogue). For Backlog, Refining, Ready, and the transitions B1-B7 and handover-ready, those files and this layer replace the older text of the layers below. The own part of this process starts at the pull.

What changed in this process:
- Intake is now Backlog and Refining. The intake sitting of the person stays one sitting: P1, P2 when needed, P3, and the approval of the intake pull request.
- T1 is now B1 plus handover-ready. The approval of the intake pull request is the proof of P3 (A2, HARD) and the dispatch permit; the permit conditions (intakecheck.py, "eligible: yes", the merged intake record) are now conditions of the pull T6.
- The role id requester is now po; the name of the role stays requester.
- A return (T10, T16, T21, T23) and a stale record (B5) go to Refining (before: Intake).
- T2b (D14 since 2026-12-20): a ready item that is not eligible for the unattended run stays in this repository; the process owner pulls it into an attended session (no hand-over to another process).

### 0.1 The shared states and transitions (the same in each process)

| State (id) | Limit in this process |
|---|---|
| Backlog (backlog) | none |
| Refining (refining) | 3 |
| Ready for development (ready) | none on entry; maximum 6: no new refinement (B1) starts at or above it; stale after 14 working days (B5) |

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| B1 | Backlog -> Refining | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it | PO | P1 on record: "ok", answers, "skip", or "route <route>" of the PO; the split approval of the PO (B4) is the P1 of each child; Refining below its limit; Ready below its maximum, when the process sets one (backlog-process.md section 9) | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum |
| B2 | Refining -> Backlog | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions | PO | the decision of the PO, or the cap report of cycle.md | none |
| B3 | Backlog -> Removed | The PO declines or removes the item ("remove <key> <reason>") | PO | the decision of the PO with a reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| B4 | Refining -> Removed | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") | PO | split: each child exists, pushed after the yes of the PO to the exact list, with a "split from" link; each child starts in Backlog; remove: the decision of the PO with a reason | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO |
| handover-ready | Refining -> Ready for development | The PO answers "ready <key>" to the question "Is this item ready to build?" | PO | the contract H1-H8 of ../common/handover.md section 2 | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process |
| B5 | Ready for development -> Refining | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process | PO | the reason; for a changed rule: the decision of the PO ("change <text>" or "return <key> <reason>") | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit |
| B6 | Ready for development -> Backlog | The PO parks a ready item ("park <key>") | PO | the decision of the PO | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready |
| B7 | Ready for development -> Removed | The PO removes a ready item ("remove <key> <reason>") | PO | the decision of the PO with a reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |

### 0.2 The older ids of this process

| Older id | Now |
|---|---|
| T1 | B1 + handover-ready |
| T3 | B3 |
| T4 | B1 + T4 |
| T5 | B1 + B4 |
| T7 | B7 |
| T8 | B5 |

### 0.3 The pull, the way back, and the expedite exception (own transitions)

- The pull: dispatch on a free slot (event E1 or the dispatch job). Who: no person at the pull; the intake record in the approved intake pull request is the permit. Commitment point: Building. Human stop: none (A1 covers it). Each pull runs readycheck.py again.
- The way back (../common/handover.md section 4): T10, T16, T21, T23, each to Refining, also over its limit; the way into Ready is handover-ready again.
- The expedite exception (../common/handover.md section 5): T30, from Backlog. Owner decisions D11, D12: a user report, taken in by the service desk or another person, becomes a hotfix task; the agent starts at once (unattended allowed); human check 1 approves the investigation (T31), check 2 is the Go on the sha. Details: [hotfix-attended.md](hotfix-attended.md).

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| T2 | Backlog -> Backlog | not eligible for the unattended run | agent | intakecheck.py exit 3 with its rule; the item is marked 'Build: attended' and follows the normal intake; no hand-over to another process (D14); fixed date that the unattended run cannot meet (TEST-FIX: C16) | intakecheck.py exit 3; dispatch never pulls an item without 'eligible: yes' |
| T4 | Refining -> Tracking (feature parent) | feature intake approved with 2-5 children | PO | each child has its own flow file and passes B1 + handover-ready in the same intake PR; intake PR approved by the requester and merged | same branch rule as B1 + handover-ready |
| T6 | Ready for development -> Building | free slot | agent | Building below 2; AUTONOMY=on; change fail rate of the last 10 production deployments at most 2 (or the SLO error budget when set); caps: --max-turns, --max-budget-usd, timeout-minutes; runner image of Layer 4; used budget of the item over all runs is under its limit; a re-intake must raise the limit in the record to run again (DEFAULT, TEST-FIX: C11); readycheck.py exit 0 again; intakecheck.py exit 0 [ALIGN: handover: the dispatch permit, moved from T1]; eligible: yes [ALIGN: handover: the dispatch permit, moved from T1]; intake PR to process/intake opened by the bot intake workflow as one squashed bot commit, so the requester is never the last pusher; approved by the requester, who enables auto-merge in the same act; merged by the server (TEST-FIX: SC1) [ALIGN: handover: the dispatch permit, moved from T1]; backlog-push runs after the merge; a failed push keeps the item in Refining with 'push pending' (ALIGN: handover), and the dispatch job tries again each hour (TEST-FIX: SC1) [ALIGN: handover: the dispatch permit, moved from T1] | dispatch job runs movecheck.py before claude -p; fail closed when a value cannot be read |
| T10 | Building -> Refining | question, cap, time box, too big, or scope widening, or the run failed (crash, killed, non-zero exit without a move) (TEST-FIX: C10) | agent | a product question, a new package or service, a path outside 'may change', budget or time box spent, cycle.md cap, more than 7 rules or diff over the size cap, or AUTONOMY=off; a run that ends without T9 or T10 gets T10 from the dispatch job with the exit, the log link, and each denied command; no automatic retry of a failed run (DEFAULT, TEST-FIX: C10); budget: the total of all runs of the item, read from the run logs (TEST-FIX: C11); "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | --max-budget-usd and --max-turns end the run; timeout-minutes; scopecheck.py exit 1 |
| T16 | Verifying -> Refining | 2 fix rounds used | agent | round count; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | cycle.md cap counted by workcheck.py |
| T21 | Awaiting Go -> Refining | No-go fix: a rejection whose comment does not start with 'remove:' (ALIGN: H; was 'drop:'), also a rejection without a comment (DEFAULT, TEST-FIX: C13) | release_approver | rejection in the host with a reason; nothing was merged; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | host rejection ends the deployment job; main is unchanged |
| T23 | Awaiting Go -> Refining | no Go within 5 work days | agent | deployment request cancelled; PR kept open as draft; c_returned names the backup release approvers of setup A2; the re-intake changes 'Release approver' or 'Go by' in an intake PR (DEFAULT, TEST-FIX: C14); the next item in Go order gets the request (TEST-FIX: C15); "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | evidence.py marks the package expired; the deploy job refuses an expired package |
| T2b | Ready for development -> Building | attended pull: the process owner starts an attended session for an item marked 'Build: attended' (D14) | process_owner | decision line 'pull <key>'; readycheck.py exit 0 again; same rules: pull request, checks, a Go on the sha, merge after the Go; the bot account pushes (D13) | movecheck.py --to building --attended |

### 0.4 Roles and stops

| Role id of this process | Role of ../common/roles.md |
|---|---|
| po (Requester) | product-owner (this process names the person requester) |
| release_approver (Release approver) | release-manager |
| process_owner (Process owner) | tech-lead; also flow-lead |
| agent (Delivery agent) | agent (does the software-engineer steps) |
| review_agent (Review agent) | agent (does the reviewer, test-engineer, and security-engineer steps) |
| ci (CI/CD server and host rules) | automation (kept by the devops-engineer) |

The stops P1, P2, and P3 are those of ../common/backlog-process.md section 10 and ../common/handover.md section 7. In the stop table of this file: H1 = P1; H2 = P2; H3 = P3; H4 = the proof of P3 (A2, HARD) and the dispatch permit. The count for one small item does not change: P1 and P3 before the pull.

Check: processcheck.py gives 0 errors and 0 warnings on process.json after this alignment. The files before it are process.md.pre-handover.bak and process.json.pre-handover.bak.

## Layer 1: outline

**Purpose.** Deliver small, well-specified changes from a request to production with agents and automated hard checks between two human moments: the intake (request, goal, limits) and the last check before production (Go). Read in the EU HLEG terms, this is human-on-the-loop for the run plus human-in-command for the use of the process and the release; "human out of the loop" is not a defined term [S5] (VAL-FIX: F-15, "read as"). The process adds the team level (board, WIP, events, metrics) on top of /flow, which does the work on ONE item [S60 section 2; S61].

**The owner's rule (VAL-FIX: F-01).** On the unattended path a person acts on an item at 2 moments only: intake and the last check; a hotfix has its own 2 checks (D12), and an attended build (D14) adds the work of the person in the session. Each case that needs another human act (a question, a cap, a guarded path, a No-go with a fix, a Go timeout, a stale record) does not wait inside the process: the item goes back to Refining with a written reason and waits for the next intake, or it leaves by hand-over to the team's human-in-the-loop process. The stop right (remove an item, the kill switch) and two governance events (autonomy review, postmortem) are not decisions on the item path: they are the "stop" and the "decide when and how to use the system" of human-in-command [S5; S7 "stop button"].

**Choose it when:**
- Most requests are small, clear, and testable: a goal, scope, criteria a machine can run, and the files to change [S24; S30; S19; S29; S31].
- The repository has continuous delivery: a deployable main branch, fast tests, a pipeline, a rollback [S10; S11].
- The git host can enforce required checks and a non-author approval bound to one commit (variant A or B, 2.6; Layer 4 A1) [S38; S39; S74; S75].
- The team wants fewer approval stops: heavyweight external approval hurts delivery and does not lower the change fail rate [S9].

**Do not choose it when:**
- The work touches security, personal data, authentication, production-critical code, or an incident [S24]: such items are built in an attended session in this repository (T2, T2b, T11; D14); a hotfix is taken by the agent at once (T30; D12). See [hotfix-attended.md](hotfix-attended.md).
- The work is complex, broad, or ambiguous [S24; S30]: epics, new products, new UX designs, architecture decisions (DESIGN: they need the grills and design gates of a person [S61]).
- The product is a high-risk AI system in Annex III of the AI Act [S7; S8] (DESIGN: refuse; not legal advice).
- The team cannot measure: no study tests a pipeline with a person only at the ends, agent PRs are merged less often than human PRs [S35], and DORA links AI use to worse stability [S14; S15].

**Roles:** requester (human: intake), release approver (human: Go), process owner (human: guardrails and governance) [S6 GOVERN]; delivery agent (headless Claude Code under its own bot identity) [S17; S18]; review agent (fresh context, read-only tools, own CI job) [S59; S58]; CI/CD (required checks, deploy, rollback) [S38; S43]. One person may wear all three human hats (solo, 2.7).

**Cadence:** continuous flow, no iterations (DESIGN: small requests; Kanban needs no fixed cadence [S2]). Intake on demand; dispatch on events; one Go per item, any time; digest daily; governance events on triggers.

**Board:** Backlog | Refining (3) | Ready for development (maximum 6) | Building (2) | Verifying (2) | Awaiting Go (3) | Releasing (1) | Done; side states Tracking (feature parents, 2), Removed (Handed over is gone: D14). ALIGN: handover: Backlog and Refining replace Intake; "intake" stays the name of the sitting of the person.

```mermaid
flowchart LR
  %% ALIGN: handover: the shared front B1-B7 and handover-ready; the intake sitting covers B1 to handover-ready
  RQ([Request]) --> BL[Backlog]
  BL -->|B1 intake: grill-goal, P1| RF[Refining: Know, item, refine, limits]
  BL -.T2 not eligible: Build attended.-> BL
  BL ==>|T30 hotfix task: agent at once; T31 check 1| BU
  RF -->|handover-ready person: ready + intake PR approval| RD[Ready for development]
  RF -->|T4 feature with 2-5 children| TR[Tracking]
  RD ==>|T2b attended pull| BU
  RD -.B5 rule changed, stale.-> RF
  RD -->|T6 dispatch| BU[Building: agent]
  BU -->|T9 final gate scripts, PR| VE[Verifying: CI + review gate + staging]
  BU -.T10 question, cap, too big.-> RF
  BU -.T11 guarded path, high risk: attended.-> BU
  VE -.T15 fix round, max 2.-> BU
  VE -.T16 2 rounds used.-> RF
  VE -->|T14 checks green, candidate sha| AG[Awaiting Go]
  AG -->|T20 person: Go for one sha| RL[Releasing]
  AG -.T21 No-go fix, T23 timeout.-> RF
  RL -->|T25 post-deploy green, merged| DN([Done])
  RL -.T26 rollback + new request.-> RM([Removed])
  DN -.E6 Learn: new request.-> RQ
```

Removed is reachable from every non-terminal state (B3, B4, B7, T12, T18, T22, T26, T29). ALIGN: handover: "intake" is the sitting of the person (B1 to handover-ready and the intake PR approval), not a state. **Human acts per item: intake moment (3-4 acts in one sitting) + last-check moment (1 act)**; table 2.5.

## Layer 2: mechanics

### 2.1 Events

| Id | Event | Cadence, timebox | Inputs | Outputs (where) | Decides | Preparation (skill) |
|---|---|---|---|---|---|---|
| E0 | Setup | once and after each guardrail change; 60 min (DESIGN) | host plan and rules read back | `## Process`, settings.json, workflows, branch rules, environment, CODEOWNERS | process owner | work-process:process-setup (new) |
| E1 | Intake session | per request; 30 min (DESIGN: one sitting holds grill, refine, approval: B1 to handover-ready; ALIGN: handover) | request in Backlog, or an item back in Refining with its reason | flow file `## Intake`; item and spec; intake PR | requester | delivery-flow:flow (planned, /flow phase 1) + user-story, bug-item, feature, refine |
| E2 | Dispatch | on merge, on a free slot, one retry per hour after a failed start (VAL-FIX: F-07 efficiency; DESIGN: no polling without work) | flow file, `## Process` | run.md; move line | nobody (movecheck.py) | work-process:dispatch (new) |
| E3 | Release check (Go) | per item, when it waits in Awaiting Go; 15 min (DESIGN) | evidence package for one sha | Go or No-go in the host, copied to the release record | release approver | delivery-flow:prepare-release (planned, /flow phase 4) |
| E4 | Daily digest | each work day; no meeting, no decision, reading optional | move log, flow files | docs/process/board.md | nobody | work-process:board (new) |
| E5 | Autonomy review (governance, optional; not an item stop) | after a rollback, a No-go, a change-fail-rate stop, or 20 done items; at least monthly; 30 min (VAL-FIX: F-01, efficiency; DESIGN: no source gives a cadence; the trigger is the information) | metrics 2.11 | docs/process/reviews/<date>.md; policy-log.md | process owner | work-process:cycle (mode review) (new) |
| E6 | Learn | after release, async; Done does not wait [S60 section 2] | release record | `## Learn`; findings as new requests in Backlog (ALIGN: handover) | requester at the next intake | delivery-flow:operate (planned, /flow phase 6) |
| E7 | Postmortem (governance; not an item stop) | after each rollback (T26); 30 min (DESIGN) | release record, logs | docs/process/postmortems/<date>-<key>.md | process owner | delivery-flow:operate (planned) |

E5 and E7 apply "the less oversight ..., the more extensive testing and stricter governance" [S5] at team level. VAL-FIX: F-11: E1, E3, E6 depend on /flow phases 1, 4, 6 [S60 D12, section 8]; until they ship, the process is not usable end to end.

### 2.2 States, policies, WIP

| State | Entry policy | Exit policy | WIP | Owner |
|---|---|---|---|---|
| Backlog | A new request: a flow file with "**Board:** backlog", or a tracker item that a person made (spec:draft) [ALIGN: handover]; A parked item (B2, B6), or an item that a rule of the process sends back; It is an option: no commitment, and the PO can remove it at no cost [BP2] | B1 to Refining: P1 on record, Refining below its limit, Ready below its maximum; B3 to Removed: only the PO, with a reason; A hotfix leaves by the expedite transition of the process (handover.md section 5) | none | PO |
| Refining | B1 from Backlog; B5 from Ready; the way back from development (handover.md section 4), also over the limit [ALIGN: handover]; The flow file has the route line and the Grill 1 answers or the skip line | handover-ready to Ready: the contract of handover.md section 2 (readycheck.py exit 0) and the "ready <key>" of the PO; B2 to Backlog (park, or 3 refine rounds with open questions); B4 to Removed (split or remove); A feature or an epic leaves by the parent transition of the process | 3 | PO |
| Ready for development | The first time only by the transition handover-ready [ALIGN: handover]; Back from the pull state of the process when nobody started the item (the reverse of the pull, for example the end of a Sprint): no new approval, and readycheck.py runs again at the next pull; The contract of handover.md section 2 is true; nobody started; the process has not pulled the item yet | The pull of the process (handover.md section 6); readycheck.py runs again at the pull; B5 to Refining (a rule changes, a gap, or a stale record); B6 to Backlog (park); B7 to Removed | none on entry; maximum 6 for the start of refinement | PO |
| Building | movecheck: room, `AUTONOMY=on`, change fail rate under the limit (2.9), caps [S18; S17] | T9; T10 back to Refining; T11 switch to attended (D14); T31, T32, T33 hotfix check 1 (D12); T12 stop | 2 (owner budget: at most 2 concurrent agents [S64]) | agent |
| Verifying | PR open, branch up to date, required checks running | T14; T15 fix round (cap 2, cycle.md [S60]); T16; T17 code owner review (stays, D14); T18; T19 spike | 2 (DESIGN: review is where the queue forms [S16]) | ci |
| Awaiting Go | checks green on head sha X, X up to date with main, staging runs X, package for X | T20 Go; T21 No-go fix; T22 No-go drop; T23 no Go in 5 work days (VAL-FIX: F-17; DESIGN); T24 main moved | 3 (DESIGN: at most 3 packages wait for one person [S26]) | release approver |
| Releasing | Go recorded by the host for X | T25; T26 | 1 (DESIGN: one production change at a time, so a failure has one cause and the Go binds to one sha) | ci |
| Tracking | feature intake approved with 2-5 children | T27 each child Done or Removed, at least one Done; T29 (T28 removed: no hand-over, D14) | 2 (DESIGN) | agent |
| Done, Removed | terminal; no move out: a new request instead [S60 loop 6] | - | - | requester |

VAL-FIX: F-05: the old state Needs attention is gone. Every started item is in a limited state (Building, Verifying, Awaiting Go, Releasing), so WIP is controlled "from started to finished" [S2]; time waiting for a person happens in Backlog, Refining, and Ready for development, before the commitment point Building and outside the cycle time (ALIGN: handover, common.md C8).

### 2.3 Classes of service and pull order

Classes [S4]: **Fixed date**, **Standard**, **Intangible** (chores). **Expedite** only for a hotfix (D11, D12): T30, at most 1; the agent starts at once, also unattended; check 1 (T31) approves cause, impact, and fix scope; first in the Go order; merged only after its Go. A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item.
Pull order (DESIGN: finish before start; "If cycle times are too long, the first action ... is lowering WIP" [S70]): (1) items back from a fix round; (2) fixed date when the due date minus the SLE is today or earlier; (3) standard by intake order; (4) intangible when no standard item waits more than 2 work days. Item-level rule (VAL-FIX: F-05; "actively manage items" [S2]): an item whose age reaches 85% of the SLE is first in the digest; at 100% the dispatch job sends it back to Refining with its state (T10).

### 2.4 WIP limits and the SLE (VAL-FIX: F-04)

The WIP limits come from the owner budget (2 agents [S64]) and from one Go at a time (Releasing 1), not from a formula. The SLE is a **best guess with no history: 85% of items in 5 work days or less** (an example; the person gives the number at setup; ALIGN: C1-C6). The Kanban Guide allows this: the SLE is based on historical cycle time, and "if historical cycle time data does not exist, a best guess will do" [S2]. No report states an SLE or a throughput number as a fact before 20 done items.
Little's Law (average WIP = average throughput x average time in the system [S3]) is used only on measured data: each month flowmetrics.py computes the three averages from the move log and reports when they do not agree. Little calls the finite form "the measurement business, not the forecasting business" [S3]; it gives averages, while the SLE is a percentile, so the two are never compared directly. When the measured 85th percentile is above the SLE, E5 lowers WIP first [S70].

### 2.5 Human acts per item

| Stop | Step | Person | Sees | Decides | Proof | Applies |
|---|---|---|---|---|---|---|
| H1 (A1) goal and limits | intake: P1, B1 | requester | route line, grill-goal questions, the 8 intake fields with defaults (one message) [S61 2.1] | answers, `ok`, `skip` | A1 SOFT: session text | each item |
| H2 (A1) refine questions | intake: P2, in Refining | requester | open questions with options (0-1 message) [S63 step 4] | answers | A1 SOFT: session text | only with questions |
| H3 (A1) ready | intake: P3, handover-ready (ALIGN: handover) | requester (PO of this process) | in its own message: the changed item or the changes, the readycheck.py result, the signals; "Is this item ready to build?" [S63 step 6] | `ready <key>`, `change`, `split`, `park`, or `remove <key> <reason>` | A1 SOFT alone; the intake PR approval (H4) is the A2 HARD proof of P3 (handover.md section 6); refine sets spec:ready | each story, bug, chore, and spike; a feature: once per child |
| H4 (A1) intake PR approval | intake (same sitting) | requester | intake PR: item, spec, record, limits, eligibility | approve or request changes (host) | A2 HARD: non-author approval on the server | each item; again at each re-intake |
| H5 (A2) Go | last check | release approver | evidence package for one sha (2.10) | approve = `go`; reject = `no-go` (fix); reject with the comment `remove: <reason>` = drop | A2 HARD: environment approval (A) or approving review (B) on the server | each item except a spike |

Count per route (from this table; ALIGN: J1-J4: the table has the common format, and the 5 acts are the 2 common stops A1 and A2): small addition, fix, upgrade, refactor: H1, H2 (only with questions), H3, H4, H5 = **2 moments, 4-5 acts** (today about 8 for a medium story [S62 section 1]). Spike: H1-H4 only; the answer is input to the next intake (T19). Feature with k stories: one intake sitting (H3 k times, one H4), then one H5 per child. Hotfix: 2 acts, check 1 (T31) and the Go (D12). Epic: split at intake. Attended build (D14): the same intake and Go, plus the session of the process owner. Plan gate, Grill 2, UX "Approved:", tech-design "Accepted:": 0 (2.9; such items are not eligible). A return to Refining (ALIGN: handover) (T10, T16, T21, T23, B5) is a new intake moment, not a third moment inside the run.
**Counting rule (TEST-FIX: all cases).** Count per run: from an intake moment to a terminal state or back to Refining. Each run has at most 2 moments: one intake moment and one last-check moment. Each human act on an item is at an intake or at a last check; a run with a third moment is a defect of the process.
VAL-FIX: F-12: H3 and H4 stay 2 acts in 1 sitting. DESIGN: refine.md requires the "ready" answer in its own message and only refine sets spec:ready [S63]; that answer is SOFT; H4 is the HARD proof. Open question 4.
Stop right (not an item act): a `remove:` comment by a requester account (B3, B4, B7, T12, T18, T29) or `AUTONOMY=off` by the process owner.

### 2.6 Proof of a human decision, and the merge and Go design

Proof sources, checked against the hooks docs and setup research-A (VAL-FIX: F-10, coordinator request; ALIGN: A: rows (a) to (d) are the sources A1 to A4 of common.md):
| Source | Verdict | Basis |
|---|---|---|
| (a) UserPromptSubmit hook records the typed text | SOFT | the harness gives the hook the `prompt` field "containing the submitted text" [S21], so the model cannot write it; but the hook "don't fire only on prompts you type": also on a scheduled task or /loop, a background subagent report, a message from another session [S21], and the input has no user identity [S21 common fields]. Used only as a log of the intake sitting |
| (b) approval of the PR, or of the deployment, by a user who is not the author, with branch protection | HARD, server side | "require that the most recent reviewable push must be approved by someone other than the person who pushed it" and "Do not allow bypassing" [S39]; required reviewers and "Prevent self-review" for environments [S42; S74]. The agent pushes as the bot, so a person's approval is the only way through |
| (c) tracker or PR comment by the person's account | HARD on identity only while the runner holds no person's token; SOFT otherwise | the host records the author of a comment, and actorcheck.py reads it through the API (DESIGN); a PreToolUse matcher on tracker tool names does not stop `gh`, `az`, `curl`, or the web UI [S21; S22]. Used only for the stop right |
| (d) AskUserQuestion answer | SOFT | the model chooses to ask; with `askUserQuestionTimeout` an unanswered question closes and "Claude proceeds on its own judgment" [S71]. Not used |
So the two binding decisions (H4, H5) are (b); local hooks are a second layer only, as hooks act only inside a session and local git hooks can be skipped with --no-verify [S21; S65]. The agent never writes "Approved:" or "Go:": evidence.py and move copy the line from the host record.

**Merge and Go (VAL-FIX: F-02, F-03).** Nothing merges to main before the Go, so a No-go leaves main unchanged; the Go binds to one commit sha X:
- **Variant A, deploy before merge** (GitHub public repositories on any plan, private on Enterprise [S74; S75]; Azure DevOps with an environment Approval and a status-check policy [S49]; GitLab Premium with deployment approvals [S48]). The PR head X must be up to date with main [S38]. The deployment job for X waits for the production environment; the release approver approves it (H5) and in the same moment enables auto-merge on the PR [S76]. The pipeline deploys X, runs the post-deploy check, and the branch rule "Require deployments to succeed before merging" [S39] lets the server merge. Merge actor: GitHub auto-merge, enabled by the release approver (DESIGN: keeps the plan floor "the agent never merges" [S60 8]). A failure rolls production back to main, which never held X.
- **Variant B, approve then merge** (GitHub Pro or Team private repositories: "Protected branches", "Required pull request reviewers", "Code owners" [S75], but required reviewers for environments only on public repositories [S74]). H5 is the approving review on the PR at head X, with stale approvals dismissed and the most recent push approved by a non-pusher [S39; S38]; the release approver enables auto-merge; the server merges after the checks; the pipeline deploys exactly the merge commit (tree equal to X, treecheck.py). A failed post-deploy check rolls production back, locks dispatch, and opens a revert PR whose approval is a governance act of the release approver (DESIGN; open question 9).
- **Refuse:** GitHub Free private repositories (environments only on public repositories [S42]; protected branches not listed for them [S75]), GitLab Free (no deployment approvals or approval rules [S48]), or any host where setup cannot read the rules back.
- **Binding checks:** the deploy job fails when its sha differs from the PR head (API) or the package expired; Releasing has WIP 1; merge queue is not used (VAL-FIX: F-02: its plan limits were not verified on the docs [S40]).
- **Solo personal repository:** public: variant A. Private on Pro: variant B. Private on Free: refuse and offer Kanban.

### 2.7 Definition of Done, and the solo path

Done = (1) required checks green on X and up to date [S38]; (2) Go recorded by the host for X [S42; S39]; (3) post-deploy check or canary green [S43; S44]; (4) merged, tree of main = tree of X; (5) release note [S60 8]; (6) c_results posted [S60 8]; (7) flowstate.py check --final, except learn [S60 6.3]. An item that does not meet it is not released [S1]. Learn is not part of Done (E6).
**Solo (DESIGN; open question 3; VAL-FIX: F-14; ALIGN: E7):** one person wears the three human hats; the bot is the author, so the person is a non-author for H4 and H5. The merge has no separate human review: the required checks and the review gate carry it. DORA asks for approval by "someone other than the author" [S9]; whether an AI reviewer counts is UNVERIFIED: in SWE-PRBench, 8 models found 15-31% of human-flagged issues in the diff-only configuration [S36], and a Code Review result "doesn't approve or block" by itself [S58]. So H5 is the human check of the Definition of Done.

### 2.8 Intake record and eligibility

`## Intake` holds 8 fields; intakecheck.py exits 1 when one is empty (DESIGN from the research checklist on [S24; S30; S19; S29; S26; S27]): (1) request and goal with a measure; (2) scope, paths that may and may not change; (3) machine checks (Behaviour spec; chore: checks table; spike: question and time box); (4) risk class; (5) limits: budget, turns, time box (network domains are a project setting, 2.9); (6) unsure = back to Refining, never a guess [S29; S61 2.2]; (7) rollback rule and post-deploy check; (8) release approver.
**Eligible** only when each holds (exit 3 otherwise): route small addition, fix, upgrade, refactor, spike, or feature with 2-5 stories [S60 3.1] (VAL-FIX: F-18: route names as in the plan); not epic, new product (a hotfix is always taken, by T30, D12; an item that is not eligible is built attended, D14); no security, personal data, authentication, production data, money, incident [S24]; no new UX design and no arch signal (package, external service, schema change) [S61 2.2]; no "may change" path under CODEOWNERS guarded paths [S41].

### 2.9 Controls that replace each human gate

| Gate replaced | Control | Moment | HARD or SOFT |
|---|---|---|---|
| Plan gate (/flow "plan gate", VAL-FIX: F-15) | fresh plan review 0 blocking + scopecheck.py + assumed lock only when each test checks one scenario word for word (spec.md:78-80, VAL-FIX: F-11) | Building | SOFT review + HARD script in CI |
| Grill 2 | technical limits at intake; assumed answers listed in the package; product, package, service questions = back to Refining [S61 2.2] | T10 | SOFT. VAL-FIX: F-13: no hard check replaces the human judgement of the design; the item is limited to what the intake record permits |
| Locked tests | speclock CI job + dev-flow guard hook (PreToolUse, fails open) [S62 5.1] | each push | HARD in CI |
| Final gate | workcheck.py --final in a Stop hook (fails open on its own error [S21]) and as a required check | T9, T14 | HARD in CI |
| PR review by a person | review gate: read-only claude -p in a fresh context; status from the CI app as expected source ("If the status is set by any other person or integration, merging won't be allowed" [S38]) [S59; S58] | T14 | HARD as a gate, SOFT as a judge (15-31%, diff-only [S36]) |
| Code owner | CODEOWNERS required review on guarded paths [S41]: the item stays and the code owner reviews; an unattended run stops (T11, T17; D14) | T11, T17 | HARD |
| Mutation check | mutate.py on changed lines [S37]; benefit for agent code unproven | T9, T14 | HARD in CI |
| Merge by a person | auto-merge enabled by the release approver at H5 [S76], after the Go (2.6) | T20, T25 | HARD |
| Cost and run time | --max-turns, --max-budget-usd ("can pass the cap"), timeout-minutes, concurrency [S18; S17] | T6-T10 | HARD, approximate |
| Release safety | change fail rate of the last 10 production deployments above 2 stops dispatch (VAL-FIX: F-06; DESIGN: measurable from the deployments [S12]); an SLO error budget only when A7 gives an SLO query, read by movecheck.py, fail closed [S46] | T6 | HARD |
| Rollback | canary or post-deploy job with automatic rollback [S43; S44]; flags for larger changes [S45]; provenance [S47] | T25, T26 | HARD |

**Runner and input controls (VAL-FIX: F-08, one row per incident class):**
| Risk (incident) | Control | HARD or SOFT |
|---|---|---|
| Self-written script deletes $HOME (claude-code 88462 [S33]); drive wiped (Antigravity [S72]) | disposable container: no mount of the real home, a throwaway $HOME, no host Docker socket, only the project checkout; a CI lint of the workflow file checks these lines; "the container is the boundary" [S18] | HARD (container) |
| Production database deleted (Replit [S32]) | no production credentials in the runner; test and staging databases hold no production data; migrations are a guarded path and never run from the runner on a shared database | HARD (credentials) |
| Over-scoped token (Amazon Q [S34]) | bot token: Contents, Issues, Pull requests only [S17]; default GITHUB_TOKEN read [S67]; no admin, not on any bypass list (read back) | HARD |
| Prompts approved by a mod | `--permission-mode dontAsk` denies what would prompt, "though a mod you installed can still approve some of those calls" [S18]: the runner image installs no mods | HARD with that rule |
| Secret pushed | push protection [S66] with delegated bypass, so the bot cannot bypass [S77] | HARD only with delegated bypass; else SOFT (write access bypasses with a reason [S66]) |
| Untrusted input (prompt injection: Codex docs advise to "allow only the domains and HTTP methods you need" [S28]) | the agent acts only on the approved intake record on process/intake and the criteria; policy mode of the build reads the ticket from docs/work/<key>/ticket.txt copied at intake, not the live tracker or its comments (dev-flow build references/ticket.md:12, :20); review-comments acts only on review-gate findings and comments of listed people (actorcheck.py) (TEST-FIX: C9); tracker, PR, web, and package text is data; the network allow list is a project setting of the process owner, not an intake field | allow list HARD; "text is data" SOFT |

### 2.10 Evidence package for the Go (docs/releases/<date>-<key>.md)

One package per item and sha X (VAL-FIX: F-03, F-07). evidence.py generates sections 1-6 and 8 from CI artifacts; the agent writes only a marked free-text part; DESIGN: an agent's own report is not a measure (developers believed AI sped them up by 20% while they were 19% slower [S68]; the 2026 update has intervals that include zero [S73]). (1) sha X, the commits between main and X, diff stat, scopecheck output against the intake record; (2) acceptance checks, one line per rule; (3) mutation and coverage; (4) review-gate findings and their state; (5) security scan, new dependencies, secrets scan [S23]; (6) cost and time against the limits; (7) release plan: environment, canary, rollback trigger, the stop; (8) provenance and run logs [S47]; (9) **what the pipeline does not check**: a fixed list that the process owner writes at setup; (10) the options and the default: no answer in 5 work days = back to Refining (T23), never a Go.

### 2.11 Metrics (flowmetrics.py; definitions in process.json)

Flow [S2]: WIP, throughput, work item age, cycle time (last entry into Building to Done), SLE (best guess until 20 items), intake wait, Go wait. Delivery [S12]: change lead time, deployment frequency, change fail rate, failed deployment recovery time. Autonomy: return-to-intake rate [S29], No-go rate (near 0 with a rising change fail rate = rubber-stamp signal [S26]; VAL-FIX: F-07: the old "2 minutes" number is removed), escaped defects [S16], agent cost per item (client estimate [S18]), human acts per item [S5]. DORA warns against one metric as a goal [S12].

### 2.12 Periods, cancel, failure

No iteration ends, so no carry-over (DESIGN [S2]). Each item has a time box: at the end, T10 sends it back to Refining with its state. Awaiting Go ends after 5 work days (T23). Cancel: the stop right closes the PR; nothing is on main before the Go. A failed post-deploy check: rollback by the pipeline, the item goes to Removed, a new linked request with `source: <key>` goes to Backlog; never a reopen [S60 loop 6] (ALIGN: D4b, D5: here the default branch never holds the change after a rollback, because variant A merges after the green check and variant B reverts, so the item always goes to Removed). A change-fail-rate stop: dispatch starts nothing until E5 decides.

### 2.13 Branches, Go order, and run failures (TEST-FIX)

- **Where records live (TEST-FIX: SC1, C15).** main moves only when a released item merges (Releasing WIP 1), so "X up to date with main" stays true for the first item in Go order. Intake records are on the protected branch process/intake: a ruleset [S38] requires a PR, a code-owner review of docs/flow/** by the requester group, dismissed stale approvals, the most recent push approved by a non-pusher, and no bypass for the bot [S39; S41]. The requester's session pushes a draft branch; the bot intake workflow squashes it into one bot commit and opens the intake PR, so the requester is never the last pusher. The requester approves and enables auto-merge in the same act (H4) [S76]. Moves, the board, the inbox of drafts (T13), packages, reviews, and postmortems are on the branch process/board, where only the bot and the process owner may push. The item PR changes no file under docs/flow/** or docs/process/** (scopecheck.py). The CHANGELOG entry is written by the build in the item PR, so the Go covers it (dev-docs:doc-changelog, SKILL.md:16: Markdown, no format question).
- **Push after the merge (TEST-FIX: SC1).** In the intake session the item skills skip their Push step; backlog-push runs after the merge. A failed push keeps the item in Refining with "push pending"; the dispatch job tries again each hour.
- **Go order (TEST-FIX: C15).** The production approval is requested only for the first item in Awaiting Go, when Releasing is empty and X is up to date with main. The other items show "queued <n>" in c_candidate and the digest. When the first item is Done, the next item gets T24 (update, re-verify) and then its request. So each item gets one Go. The Go-timeout clock starts at the request. The host notifies the required reviewers, and c_candidate mentions them (TEST-FIX: C17). A hotfix (D11) is first in the Go order: its request comes before each queued item as soon as Releasing is empty.
- **Run failure (DEFAULT, TEST-FIX: C10).** A run that ends without T9 or T10 (crash, killed container, non-zero exit) gets T10 from the dispatch job, with the exit, the log link, and each denied command. A failed run is not retried; a failed start is retried once per hour (E2).
- **Budget per item (DEFAULT, TEST-FIX: C11).** The limits of the intake record are for the item over all runs. movecheck.py refuses T6 when the used total reaches the limit; a re-intake must raise it in the record, so the requester sees it at H4.
- **Flaky check (DEFAULT, TEST-FIX: C12).** A failed required job runs again once on the same sha. Green on the second run: the package lists "flaky: <test>" in section 9 and a bug draft goes to the inbox. Red twice: T15. The agent never skips, deletes, or quarantines a test outside the scope (scopecheck.py; locked tests [S62 5.1]).
- **No-go comment (DEFAULT, TEST-FIX: C13).** A rejection whose comment starts with "remove:" is T22 (ALIGN: H; the word was "drop:"); any other rejection, also one without a comment, is T21 (nothing is lost; the next intake decides).
- **Re-intake (TEST-FIX: SC2, C14).** After B5, T10, T16, T21, or T23 the item is in Refining; the requester gives the answer or the changed field and approves the intake PR (H4). H3 (handover-ready) comes again each time: it shows the changed rules (specsync.py diff), or "no rule changed" when refine kept spec:ready (ALIGN: handover, handover.md section 4). After a Go timeout, the PR changes "Release approver" or "Go by".
- **Split (TEST-FIX: SC5).** The split PR removes the parent (B4) and moves each child from Backlog to Ready for development (B1 and handover-ready) in one merge: one H4, H3 for each child in the same sitting.
- **Git (round 3, 2026-12-20; ALIGN: D10).** The full rule table, with the owner decisions D4-D8 and source GIT, is in [git.md](git.md). The rules above stay: GitHub flow, nothing on main before the Go, the Go bound to one sha X; the bot works on `<type>/<key>-<slug>` in its own runner checkout (D7), updates an open pull request by a merge of main and never by a force push (D5), and auto-merge squashes after the Go (D4). A hotfix stays here (D11, D12): T30 at once, check 1 (T31), first in the Go order, merge after the Go. All pushes come from the bot account, also in an attended session (D13). Details: [hotfix-attended.md](hotfix-attended.md).

## Layer 3: detail

### 3.1 Transitions

Who = decides / writes. All writes add a line to docs/process/moves.jsonl on process/board (2.13). Flow file = docs/flow/<date>-<slug>.md.

| Id | From -> to | Trigger | Who (agent may?) | Writes (where) | Hard check (mechanism, moment) |
|---|---|---|---|---|---|
| B1 | Backlog -> Refining | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it (ALIGN: handover) | PO; the agent may do the move | state Refining; route line, Grill 1 answers or "grill-goal: skipped by <name> (<date>)" | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum |
| B2 | Refining -> Backlog | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions (ALIGN: handover) | PO; the agent may do the move | state Backlog; reason and the open questions | none |
| B3 | Backlog -> Removed | The PO declines or removes the item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| B4 | Refining -> Removed | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed (resolution split, or the reason); reason and the child keys | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO |
| handover-ready | Refining -> Ready for development | The PO answers "ready <key>" to the question "Is this item ready to build?" (ALIGN: handover) | PO; the agent may do the move | spec:ready (by the refine pass); the item, created by backlog-push when it is new; "Approved: <name> (<role>, <date>, <proof reference>)" and the comment "Ready for development" with the spec fingerprint, the signals, and the links; state Ready; decision "ready <key>" with its proof reference. Requires: the contract H1-H8 of ../common/handover.md section 2 | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process |
| B5 | Ready for development -> Refining | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process (ALIGN: handover) | PO; the agent may do the move | state Refining; spec:draft when a rule changes; reason | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit |
| B6 | Ready for development -> Backlog | The PO parks a ready item ("park <key>") (ALIGN: handover) | PO; the agent may do the move | state Backlog; spec:draft; reason | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready |
| B7 | Ready for development -> Removed | The PO removes a ready item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| T2 | Backlog -> Backlog (ALIGN: D14) | not eligible for the unattended run, or a fixed date that it cannot meet (DEFAULT, TEST-FIX: C16) | agent (yes) | 'Build: attended'; reason; c_attended | intakecheck.py exit 3 |
| T2b | Ready for development -> Building (ALIGN: D14) | attended pull | process owner / agent records | `**Board:** Building`; 'Build: attended'; run.md of the session; pushes by the bot account (D13) | movecheck.py --attended |
| B3, B4, B7, T12, T18, T29 | Backlog (B3), Refining (B4), Ready (B7), Building, Verifying, Tracking -> Removed (ALIGN: handover) | stop right | requester / agent | `**Board:** Removed`; status; c_removed; PR closed | actorcheck.py; run cancelled |
| T4 | Refining -> Tracking (feature parent) (ALIGN: handover: new states) | feature, 2-5 children | requester / agent | Items table; c_intake | as B1 + handover-ready |
| T6 | Ready for development -> Building (ALIGN: handover: the pull) | free slot | agent (yes) | `**Board:** Building`; status; c_start; run.md | movecheck.py in the dispatch job, fail closed |
| T30-T33 | Backlog -> Building (T30); Building -> Building (T31 check 1 approved, T33 rejected: new round, at most 2); Building -> Removed (T32) (ALIGN: D12) | hotfix task from a user report | agent at once; check 1: release approver | investigation (cause, impact, fix scope) in the hotfix PR at head I | movecheck.py; approving review by a non-author at I, read by the dispatch job (HARD); see [hotfix-attended.md](hotfix-attended.md) |
| T9 | Building -> Verifying | final gate scripts pass | agent (yes) | PR (bot); run.md; c_review | Stop hook; repeated in CI |
| T10 | Building -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | question, cap, time box, too big, run failed (TEST-FIX: C10) | agent (yes) | `## Back to intake` (question, options, recommended answer, split proposal); c_returned | caps, timeout, scopecheck.py |
| T11 | Building -> Building (ALIGN: D14) | guarded path, high risk | agent (yes) | 'Build: attended'; c_attended; the run stops | scopecheck.py exit 4, riskcheck.py |
| T13 | Building -> Building | bug outside the diff | agent (yes) | new flow file in docs/process/inbox/ on process/board, `source:` (TEST-FIX: SC3); no tracker item [S62 6.6] | at most 2 drafts per run (VAL-FIX: F-16) |
| T14 | Verifying -> Awaiting Go | checks green, staging runs X | ci / agent records | `Candidate: <X>`; package; c_candidate | required checks from the CI app, up to date, staging deployment; nothing merges |
| T15 | Verifying -> Building | check red twice on X (one re-run, 2.13), or review gate blocking | agent (yes) | findings; replies | failed check blocks the merge; needs a free Building slot, else the item waits in Verifying, first in pull order (TEST-FIX: SC6) |
| T16 | Verifying -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | 2 rounds used | agent (yes) | open findings; c_returned | cycle.md cap |
| T17 | Verifying -> Verifying (ALIGN: D14) | code owner asked | agent (yes) | code owner review copied from the host; c_attended | server refuses the merge without it |
| T19 | Verifying -> Done (spike) | answer checked | agent (yes) | `## Answer`; c_results; PR closed unmerged | review gate status |
| T20 | Awaiting Go -> Releasing | Go | release approver (agent no) | `Go: <name> (<date>, <host link>) for <X>` copied from the host | A: environment approval; B: approving review (2.6) |
| T21, T22 | Awaiting Go -> Refining (T21; ALIGN: handover: way back), Removed (T22) | No-go fix (any rejection, also one without a comment), drop (comment starts with `remove:`; ALIGN: H) (DEFAULT, TEST-FIX: C13) | release approver (agent no) | `No-go` line and reason; c_removed for drop | host rejection; main unchanged |
| T23 | Awaiting Go -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | no Go in 5 work days after the request | agent (yes) | `Go timeout`; c_returned names the backup approvers (TEST-FIX: C14) | package expired; deploy job refuses it |
| T24 | Awaiting Go -> Verifying | main moved | agent (yes) | new head sha | up-to-date rule; deploy job compares shas |
| T25 | Releasing -> Done | post-deploy green, merged | ci / agent records | result, merge sha; c_results; release note | post-deploy job; treecheck.py |
| T26 | Releasing -> Removed | post-deploy failed | ci / agent records | rollback result; new request; c_rollback | rollback job by the pipeline |
| T27 | Tracking -> Done | children closed (T28 removed: no hand-over, D14) | agent (yes) | Items table; c_results | childcheck.py |

Not allowed: a move out of Done or Removed (a new request [S60 loop 6]); Backlog or Refining -> Building (ALIGN: handover: only Ready for development -> Building, T6) [S63; S62 6.6]; any merge before the Go (2.6). Chores and spikes have no Behaviour spec: no specsync or speclock for them [S60 3.2]. VAL-FIX: F-16: X3 is the requester's only (the process owner uses the kill switch); a spike no longer passes Awaiting Go; the digest has no decision.

### 3.2 Comment templates (numbers from command output; posted by the bot)

- **c_intake:** `Intake approved by <requester> in <PR link> (<date>). Route: <route>. Limits: <USD> USD, <turns> turns, <hours> h; paths: <globs>. Board: Ready.`
- **c_start:** `Agent run <link>, slot <n>/2, branch <name>. Caps: <turns> turns, <USD> USD, <min> min.`
- **c_returned:** `Back to Refining (next intake; ALIGN: handover): <reason>. Question: <q>. A: <option> (recommended), B: <option>. Work kept on <branch or PR>. Used: <USD>/<USD>.`
- **c_review:** `PR <link>. Tests <n>/<n>; locked rules <n>/<n>; mutation survivors <n>; scope ok; diff <n> lines.`
- **c_candidate:** `Candidate <sha>, staging check <result>. Package: <docs/releases/...>. Waiting for Go from <release approver> until <date>.`
- **c_results:** `Released <sha> after Go by <name> (<host link>). Post-deploy <result>. Merge <sha>. Tests <n>/<n>; note <link>; undo: <command>.`
- **c_removed:** `Removed by <name> (<date>): <reason>. PR: <closed link>. Follow-up: <request or none>.`
- **c_attended:** `Built in an attended session in this repository: <rule> (<evidence>). Process owner: <person>. Same rules: PR, checks, Go on the sha. Work: <branch, PR, run.md step, open findings>. Used: <USD>/<USD>.` (ALIGN: D14; was c_handover)
- **c_rollback:** `Post-deploy check failed (<check> = <value>). Rolled back to <sha>. New request <link> (source: <key>).`

Tracker posts (setup A8; ALIGN: F1, F6): the /flow default is "ask", with status and results at Release [S60 6.1, 8], and the wizard keeps that default. No person is in the run, and the board must show agent work (GitHub moves the status when an agent is assigned [S25]); so setup asks an explicit choice: `Tracker posts: auto` for status moves and these templates only, under the bot (recommended here); the intake record shows the line, so the intake approval covers it. Option "release-only" keeps the plan. New tracker items are never created in a run (T13).

### 3.3 Tracker mapping (VAL-FIX: F-09)

| State | Jira [S54; S50] | Azure DevOps [S55] | GitHub [S25; S53] | GitLab [S56] | Linear [S52] | Files |
|---|---|---|---|---|---|---|
| Backlog (ALIGN: handover) | Backlog (status category To Do) | New (Basic process: To Do), board column Backlog | Project field Status: Backlog | status Backlog (category To do) | Backlog (type backlog) | **Board:** backlog |
| Refining (ALIGN: handover) | Refining (custom status, category To Do) | New (Basic: To Do) + tag spec:draft, board column Refining | Project field Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| Ready for development (ALIGN: handover) | Ready (custom status, category To Do) | Scrum process: Approved; Agile and Basic process: New (To Do) + tag spec:ready, board column Ready | Project field Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| Building, Tracking | In Progress | Active | In progress | In progress | In Progress | `**Board:** Building`, `**Board:** Tracking` |
| Verifying | In Review | Resolved (where the type has it) | In review | In review (custom) | In Review | `**Board:** Verifying` |
| Awaiting Go, Releasing | custom, In Progress | custom, Resolved | Projects options | custom | custom (started) | `**Board:** Awaiting Go`, `**Board:** Releasing` |
| Done | Done | Closed | Done | Done | Done | `**Board:** Done` |
| Removed | Cancelled | Removed, else Closed with reason | Not planned | Won't do | Canceled | `**Board:** Removed` |

Minimum per tracker: **Jira**: a workflow that the admin can edit; template names differ, so setup maps by status category [S54]. **Azure DevOps**: custom states need an inherited process; states differ per work item type, so setup reads each type (story, bug, task) and maps by category [S55]. **GitHub**: issue statuses are in public preview [S25]; Awaiting Go and Releasing need a Project with Status options. **GitLab**: statuses are Premium or Ultimate; Free has only open and closed [S56], so setup uses labels or Files mode. **Linear**: setup reads the workflow states of the team through the API (VAL-FIX: S57 listed none). Turn off "merged = Done" automations [S53; S51]: merge is not Done here. **Files mode:** a `**Board:** <state>` line in the copy of the flow file on process/board, and board.md regenerated after each move (TEST-FIX: C18); the `**Status:**` line keeps spec:draft or spec:ready [S62 3]; a git host is still required.

### 3.4 Plugin mapping

| Step | Skill | Status |
|---|---|---|
| E0 | work-process:process-setup; dev-setup:setup (row in questions.md:63-69) | new; change |
| E1 | delivery-flow:flow (planned, phase 1); product-flow:user-story, bug-item, feature, refine | new; exists |
| B1, handover-ready, T2, T2b, B5 | work-process:intake; product-flow:backlog-push (push after the merged intake PR); user-story, bug-item, feature: Push step deferred to after the merge (TEST-FIX: SC1) | new; change |
| T6, E2 | work-process:dispatch | new |
| T9, T10 | dev-flow:build (policy mode, back-to-intake exit, ticket from the approved record (TEST-FIX: C9)) | change |
| T14 | work-process:review-gate, evidence.py | new |
| T15 | dev-flow:review-comments (autonomous mode) | change |
| T20, E3 | delivery-flow:prepare-release (planned, phase 4) | new |
| all moves | work-process:move | new |
| T9 | dev-docs:doc-changelog (CHANGELOG entry in the item PR; SKILL.md:16: Markdown, no format question) (TEST-FIX: SC1) | exists |
| T13 | product-flow:bug-item (draft-only mode) | change |
| E4, E5 | work-process:board; work-process:cycle (mode review) | new |
| E6, E7 | delivery-flow:operate (planned, phase 6) | new |
Not used: dev-team:deliver-story (G1, G2 need a person [S62 7 C14]); ux-design:ux-design (no UX design is eligible).

Specs (plugin name `work-process` is a placeholder; scripts: standard library, each with a test file):
- **intakecheck.py**: 8 fields (exit 1), eligibility (exit 3), `--stale`. **scopecheck.py**: paths, size cap, new package or host, rules > 7 (exit 1), guarded path (exit 4). **actorcheck.py**: author of a comment through the API; exit 0 only for a listed person, never the bot. **evidence.py**: the package for one sha from CI artifacts; marks expiry. **treecheck.py**: tree of main = tree of X. **movecheck.py**, **childcheck.py**, **flowmetrics.py** as in the other processes.
- **work-process:dispatch**: workflow plus skill; reads `AUTONOMY`, runs movecheck.py, starts `claude -p` in the runner image with `--permission-mode dontAsk`, caps, timeout, concurrency [S18; S17]; never merges, never deploys.
- **work-process:review-gate**: workflow on pull_request; read-only claude -p; status `review-gate` as the CI app; security review when riskcheck.py raises.
- **Changes, each off by default and on only from the dispatch job (VAL-FIX: F-11):** build policy mode; review-comments autonomous mode; backlog-push after the merged intake PR; bug-item draft-only. Acceptance test per change: without the flag the skill still stops as today (build/SKILL.md:45; review-comments "no push, no reply"; backlog-push/SKILL.md:47 [S62 6.6]).

## Layer 4: setup

/setup asks once, in one message, only the missing facts, each with a recommended answer; it shows the lines and writes after the yes; it never overwrites [S62 8]. Host changes need admin rights: setup shows the API call, runs it after a yes, and reads it back.

| No | Question | Recommended answer |
|---|---|---|
| A1 | Host, plan, visibility, admin rights | setup reads them and picks variant A or B, or refuses (2.6) [S74; S75; S42; S48; S49]; also a container runner, a post-deploy check, a rollback job with a rehearsal date [S60 8] |
| A2 | People: requesters, release approvers (at least 2 when the team has 2 or more people: any listed one can give the Go), process owner; the bot identity | solo: your account for each hat; a GitHub App as the bot (DEFAULT, TEST-FIX: C14) |
| A3 | Tracker and mapping | 3.3, with the minimum per tracker; Files mode where a state cannot exist |
| A4 | Eligibility, guarded paths, attended build, hotfix intake | 2.8; guarded: auth, migrations, CI files, .claude/, CODEOWNERS; an item that is not eligible is built in an attended session in this repository by the process owner (D14; no hand-over process); who may create a hotfix task (service desk group or named persons, D12); all pushes by the bot account (D13) |
| A5 | Default limits per item | DESIGN guesses shown with the reason; size cap 400 changed lines (small batches [S13]) |
| A6 | WIP limits, SLE guess, work calendar | 6/2/2/3/1; SLE "85% in 5 work days, best guess" (2.4); work days Monday to Friday in the time zone of the process owner (DEFAULT, TEST-FIX: C17) |
| A7 | Release: environments, canary or flags, rollback, post-deploy check; SLO query (optional) | change-fail-rate stop at 2 of 10 (2.9) |
| A8 | Tracker posts (ALIGN: F6: the wizard default is `ask`; this process cannot run with it, so the person chooses here) | `auto` for status moves and templates by the bot (recommended here), or `release-only` |
| A9 | Kill switch, network allow list, "not checked" list (2.10 item 9) | `AUTONOMY` variable; the domains the build needs |
| A10 | Runner image (VAL-FIX: F-11) | plugins of this marketplace pinned by version; held-back test folder supplied as a CI secret volume; hook scripts in .claude/hooks/, CI scripts in .dev-flow/ (ALIGN: B9); no mods; container rules of 2.9 |

Files and settings: `.claude/process.json` (the machine values; ALIGN: G1) and its mirror `## Process` in .claude/rules/delivery.md next to `## Way of working` and `## Release` [S60 D5]; .claude/settings.json (hooks, deny rules, `permissions.disableBypassPermissionsMode`) [S21; S22]; .github/workflows/autonomous-dispatch.yml, autonomous-review-gate.yml, autonomous-release.yml; CODEOWNERS; branch rule and environment through the host API; .claude/hooks/*.py and .dev-flow/*.py (ALIGN: B9); docs/process/ (moves.jsonl, board.md, reviews/, postmortems/, policy-log.md); .gitattributes `merge=union` for moves.jsonl.

| Check | Mechanism | Where | Default |
|---|---|---|---|
| Intake approval | CODEOWNERS on docs/flow/**, required code-owner review, dismiss stale approvals, last push approved by a non-pusher [S39; S41] (VAL-FIX: F-10) | server | required |
| Required checks | status checks with the CI app as expected source, up to date before merging [S38] | server | required |
| Go bound to one sha | A: environment required reviewer, prevent self-review, admins cannot bypass, deployments must succeed before merging [S42; S74; S39]; B: approving review as above | server | required |
| Bypass list | setup reads the rule back through the API and refuses when the bot or a team of the bot can bypass (VAL-FIX: F-10; not claimed from S38) | server | required |
| Post-deploy and rollback | pipeline job or canary [S43; S44] | CI | required |
| Kill switch, change-fail-rate stop | read first by each workflow | CI | on |
| Runner limits | container rules, dontAsk, caps, timeout, read-only GITHUB_TOKEN [S18; S17; S67] | CI | on |
| Dangerous commands, guardrail files | deny rules [S22]; second layer behind the container | hook | on |
| Final gate in session | Stop hook (workcheck --final, scopecheck) [S21]; `onFailure` has no effect on Stop, so the script blocks on its own error (ALIGN: B2) | hook | on (CI repeats) |
| Locked tests | guard hook + speclock CI job [S62 5.1] | hook + CI | on (the CI job is installed by setup) |
| Secrets | push protection with delegated bypass [S66; S77] | server | offered (plan-dependent) |
| Provenance | artifact attestation [S47] | CI | offered |
| Claude Approvals | .claude/approvals.yml (public beta) [S20] | server | offered |
| Lock against turning hooks off | managed settings [S69] | admin | not offered |

## Open questions (owner decision; recommended answer and reason)

1. Governance events E5 and E7 are person acts outside the item path. Keep them, optional and trigger-based? Recommended: yes; human-in-command [S5]; no item waits for them.
2. Can the review gate stand in for "approved by someone other than the author" [S9]? UNVERIFIED (15-31% diff-only [S36]). Recommended: only for eligible items, with H5 as the human check; guarded paths are built attended (D14).
3. Solo developer: bot as author, the person gives H4 and H5. Enough? Recommended: yes, with the change-fail-rate stop on; it meets the non-author rule only formally (2.7).
4. H3 and H4 are 2 acts in one sitting. Let a PR approval be refine's "ready" answer (a change to shared/refine.md)? Recommended: no for now; refine.md requires its own message [S63], and the coordinator kept that rule; revisit after 20 items. ALIGN: handover: H4 is now the HARD proof (A2) of P3 and the dispatch permit; the "ready" answer stays a message of its own.
5. Hosts without a server-side Go (GitHub Free private, GitLab Free): refuse? Recommended: refuse and offer Kanban; nothing else binds the Go to a person.
6. Feature cap of 5 stories, epics not eligible? Recommended: yes until 20 features are measured.
7. Starting guesses (budget, size cap 400, SLE 5 days, change-fail stop 2 of 10, Go timeout 5 days, stale 14 days) are DESIGN. Recommended: replace with measured values at the first E5 after 20 done items.
8. The merge is done by auto-merge that the release approver enables at H5. Accept this instead of a manual merge? Recommended: yes; the plan floor "the agent never merges" holds, and it costs no extra moment [S60 8; S76].
9. Variant B: after a failed post-deploy check the revert PR needs the release approver's approval (a governance act). Accept, or require variant A? Recommended: accept for private Pro and Team repositories; variant A is preferred where the plan allows it.

10. Where records live: intake records on a protected branch process/intake, moves and packages on process/board, so that main moves only with a release. Default applied: yes (TEST-FIX: C15, SC1). Reason: without it each intake merge moves main and makes every waiting candidate stale, which needs a second Go [S38].
11. Two items ready for Go: one approval request at a time (Go order). Default applied: yes (TEST-FIX: C15). Reason: one Go per item; Releasing WIP 1 already serializes the release.
12. A failed run (crash, killed container): back to Refining, no automatic retry. Default applied: yes (TEST-FIX: C10). Reason: the safest choice; a destructive command is a signal for a person.
13. Budget per item over all runs. Default applied: yes (TEST-FIX: C11). Reason: a loop across runs costs a person a new H4 each time, and the limit shows at H4.
14. Flaky check: one re-run on the same sha, listed in the package. Default applied: yes (TEST-FIX: C12). Reason: DESIGN; the release approver sees it, and a bug draft goes to the inbox.
15. No-go without "remove:" is a No-go fix. Default applied: yes (TEST-FIX: C13). Reason: the safest choice; nothing is lost.
16. At least 2 release approvers when the team has 2 or more people; a fixed date that the unattended run cannot meet is built attended (D14); work days Monday to Friday. Default applied: yes (TEST-FIX: C14, C16, C17, SC7). Reason: Go timeouts and missed dates go to a person early.

## Sources

Research id map (VAL-FIX: F-15), research id -> process id. research-A: S1->S1, S3->S2, S6->S4, S11->S54, S16b->S55, S20->S25, S24b->S56, S26->S57, S27b->S52, S30->S12, S36->S14, S37->S5, S38->S6, S39/S39b->S7, S40->S8, S41->S9, S41b->S10, S42->S17, S43->S18, S43b->S19, S43c->S20, S44->S23, S44b->S24, S45->S26, S46->S27, S47->S11, S48->S28, S49->S29, S51->S30, S52->S31, S53->S32, S54->S72, S55->S34, S56->S33, S57->S68, S58->S35, S61->S36, S62->S37, S64->S38, S65->S39, S66->S40, S67->S41, S68->S42, S69->S43, S70->S44, S71->S45, S72->S46, S74->S47. research-B: S3->S3, S9->S13, S12/S13->S15, S16->S73, S24->S16, S36->S58, S47->S59. setup research-B: S1->S65, S3->S38, S4->S39, S5->S41, S7->S42, S10/S11->S48, S13/S14->S49, S15->S50, S17->S53, S18->S51, S20->S66, S21->S67. setup research-A: [H]->S21, [P]->S22, [TR]->S71, managed settings->S69.

- S1. Schwaber, Sutherland: The 2020 Scrum Guide. https://scrumguides.org/scrum-guide.html. 2020-11.
- S2. Coleman, Vacanti: The Kanban Guide v2025.5. https://kanbanguides.org/english/. 2025-05.
- S3. Little: Little's Law as Viewed on Its 50th Anniversary, Operations Research 59(3) (reprint). https://projectproduction.org/journal/reprint-littles-law-as-viewed-on-its-50th-anniversary/. 2011.
- S4. Anderson, Carmichael: Essential Kanban Condensed (classes of service). https://www.thescrummaster.co.uk/wp-content/uploads/2019/09/Essential-Kanban-Condensed-v1.0.0.pdf. 2016.
- S5. EU High-Level Expert Group on AI: Ethics Guidelines for Trustworthy AI, section 1.1 (HITL, HOTL, HIC). https://ec.europa.eu/newsroom/dae/document.cfm?doc_id=60419. 2019-04-08.
- S6. NIST AI 100-1: AI Risk Management Framework 1.0. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf. 2023-01.
- S7. Regulation (EU) 2024/1689 Article 14, Article 6, Annex III. https://artificialintelligenceact.eu/article/14/. 2024.
- S8. European Commission: AI Act policy page (Annex III rules from 2 December 2027). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai. accessed 2026-12-19.
- S9. DORA: Streamlining change approval. https://dora.dev/capabilities/streamlining-change-approval/. 2025-10-30.
- S10. DORA: Continuous delivery. https://dora.dev/capabilities/continuous-delivery/. accessed 2026-12-19.
- S11. Fowler: Continuous Delivery. https://martinfowler.com/bliki/ContinuousDelivery.html. 2013-05-30.
- S12. Harvey (DORA): DORA's software delivery performance metrics. https://dora.dev/guides/dora-metrics/. 2026-01-05.
- S13. DORA: Working in small batches. https://dora.dev/capabilities/working-in-small-batches/. 2025-12-08.
- S14. DORA: 2024 Accelerate State of DevOps Report. https://dora.dev/research/2024/dora-report/. 2024-10-23.
- S15. DORA: 2025 State of AI-assisted Software Development. https://dora.dev/research/2025/dora-report/. 2025-09-23.
- S16. Faros AI: AI Engineering Report 2026 (vendor telemetry). https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf. 2026-04-09.
- S17. Anthropic: Claude Code GitHub Actions. https://code.claude.com/docs/en/github-actions. accessed 2026-12-19.
- S18. Anthropic: Claude Code headless, CLI reference, permission modes, sandboxing. https://code.claude.com/docs/en/headless. accessed 2026-12-19.
- S19. Anthropic: Best practices for Claude Code. https://code.claude.com/docs/en/best-practices. 2026-12-11.
- S20. Anthropic: Claude Approvals (public beta). https://code.claude.com/docs/en/approvals. accessed 2026-12-19.
- S21. Anthropic: Claude Code hooks reference (v2.1.353). https://code.claude.com/docs/en/hooks.md. 2026-12-18.
- S22. Anthropic: Claude Code permissions. https://code.claude.com/docs/en/permissions.md. accessed 2026-12-19.
- S23. GitHub Docs: Risks and mitigations for GitHub Copilot cloud agent. https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations. accessed 2026-12-19.
- S24. GitHub Docs: Best practices for using GitHub Copilot to work on tasks. https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results. accessed 2026-12-19.
- S25. GitHub Docs: About issue statuses (public preview). https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses. accessed 2026-12-19.
- S26. Shavit et al. (OpenAI): Practices for Governing Agentic AI Systems. https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf. 2023.
- S27. Anthropic: Our framework for developing safe and trustworthy agents. https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents. 2025-08-04.
- S28. OpenAI: Codex cloud docs. https://developers.openai.com/codex/cloud. accessed 2026-12-19.
- S29. AWS: Kiro Autonomous mode (web). https://kiro.dev/docs/web/autonomous-mode/. 2026-10-02.
- S30. Cognition: Devin docs (Instructing Devin effectively; GitHub integration). https://docs.devin.ai/essential-guidelines/instructing-devin-effectively. accessed 2026-12-19.
- S31. Google: Jules docs. https://jules.google/docs/. accessed 2026-12-19.
- S32. The Register: Replit deleted production database. https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident/. 2025-07-21.
- S33. anthropics/claude-code issues 49102, 75859, 88462 (user reports). https://github.com/anthropics/claude-code/issues/88462. 2026-08-21.
- S34. AWS Security Bulletin AWS-2025-015 (Amazon Q extension). https://aws.amazon.com/security/security-bulletins/AWS-2025-015/. 2025-07-23.
- S35. Li, Zhang, Hassan: The Rise of AI Teammates in SE 3.0 (AIDev), arXiv 2507.15003. https://arxiv.org/abs/2507.15003. 2025-07-20.
- S36. SWE-PRBench: Benchmarking AI Code Review Quality, arXiv 2603.26130. https://arxiv.org/abs/2603.26130. 2026-03.
- S37. Petrovic et al.: Does mutation testing improve testing practices? arXiv 2103.07189; Practical Mutation Testing at Scale, arXiv 2102.11378. https://arxiv.org/abs/2103.07189. 2021.
- S38. GitHub Docs: Available rules for rulesets. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets. accessed 2026-12-19.
- S39. GitHub Docs: About protected branches. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches. accessed 2026-12-19.
- S40. GitHub Docs: Managing a merge queue. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue. accessed 2026-12-19.
- S41. GitHub Docs: About code owners. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners. accessed 2026-12-19.
- S42. GitHub Docs: Managing environments for deployment. https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments. accessed 2026-12-19.
- S43. Argo Rollouts: Analysis and Progressive Delivery. https://argo-rollouts.readthedocs.io/en/stable/features/analysis/. accessed 2026-12-19.
- S44. Flagger: How it works. https://docs.flagger.app/usage/how-it-works. accessed 2026-12-19.
- S45. Hodgson: Feature Toggles (aka Feature Flags). https://martinfowler.com/articles/feature-toggles.html. 2017-10-09.
- S46. Google SRE Workbook: Example Error Budget Policy. https://sre.google/workbook/error-budget-policy/. 2018-02-19.
- S47. GitHub Docs: Artifact attestations. https://docs.github.com/en/actions/concepts/security/artifact-attestations. accessed 2026-12-19.
- S48. GitLab Docs: Merge request approval rules; Deployment approvals. https://docs.gitlab.com/ci/environments/deployment_approvals/. accessed 2026-12-19.
- S49. Microsoft Learn: Pipeline deployment approvals and checks; Branch policies. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops. 2026-12-03.
- S50. Atlassian: Configure advanced work item workflows (conditions, validators). https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/. accessed 2026-12-19.
- S51. Linear Docs: GitHub integration (pull request automations). https://linear.app/docs/github.md. accessed 2026-12-19.
- S52. Linear Docs: Assign and delegate issues; Triage; Board layout. https://linear.app/docs/assigning-issues.md. accessed 2026-12-19.
- S53. GitHub Docs: Using the built-in automations (Projects). https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations. accessed 2026-12-19.
- S54. Atlassian: What are work item statuses, priorities, and resolutions?. https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/. accessed 2026-12-19.
- S55. Microsoft Learn: Workflow states and state categories. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories?view=azure-devops. accessed 2026-12-19.
- S56. GitLab Docs: Status (work items). https://docs.gitlab.com/user/work_items/status/. accessed 2026-12-19.
- S57. Linear: workflow state types (read through research-A; S57 page lists none, VAL-FIX: F-09: setup reads the states through the API). https://github.com/linear/linear. accessed 2026-12-19.
- S58. Anthropic: Claude Code Code Review. https://code.claude.com/docs/en/code-review. accessed 2026-12-19.
- S59. Anthropic: Create custom subagents. https://code.claude.com/docs/en/sub-agents. accessed 2026-12-19.
- S60. Internal: /flow plan v2 (plan-final-v2.md, sections 2, 3, 5, 6, 8). internal note, not published: round2/plans/plan-final-v2.md. 2026-12-19.
- S61. Internal: /flow revision v3, the two grills (plan-v3-grill.md). internal note, not published: round2/plans/plan-v3-grill.md. 2026-12-19.
- S62. Internal: plugin fit (plugin-fit.md; repo facts with file:line). internal note, not published: processes/_fit/plugin-fit.md. 2026-12-19.
- S63. Repo: shared/refine.md (Ready rules, step 6, No human to ask). file:shared/refine.md. 2026-12-19.
- S64. Owner policy: the home CLAUDE.md of the owner (at most 2 concurrent agents). private file of the owner. 2026-12-19.
- S65. Git: githooks (pre-commit, --no-verify, pre-receive). https://git-scm.com/docs/githooks. 2026-04-20.
- S66. GitHub Docs: About push protection (secret scanning). https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection. accessed 2026-12-19.
- S67. GitHub Docs: Security hardening for GitHub Actions. https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions. accessed 2026-12-19.
- S68. Becker et al. (METR): Early-2025 AI and experienced open-source developer productivity. https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/. 2025-07-10.
- S69. Anthropic: Deploy managed settings; Settings precedence. https://code.claude.com/docs/en/managed-settings.md. accessed 2026-12-19.
- S70. Scrum.org, Vacanti, Yeret: The Kanban Guide for Scrum Teams. https://scrumorg-website-prod.s3.amazonaws.com/drupal/2021-01/01-2021%20Kanban%20Guide.pdf. 2021-01.
- S71. Anthropic: Claude Code tools reference (AskUserQuestion behavior). https://code.claude.com/docs/en/tools-reference.md. accessed 2026-12-19.
- S72. The Register: Google Antigravity wipes a user's D: drive. https://www.theregister.com/2025/12/01/google_antigravity_wipes_d_drive/. 2025-12-01.
- S73. METR: We are Changing our Developer Productivity Experiment Design (update of S68). https://metr.org/blog/2026-02-24-uplift-update/. 2026-02-24.
- S74. GitHub Docs: Deployments and environments (reference; plan limits of required reviewers). https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments. accessed 2026-12-19.
- S75. GitHub Docs: GitHub's plans. https://docs.github.com/en/get-started/learning-about-github/githubs-plans. accessed 2026-12-19.
- S76. GitHub Docs: Automatically merging a pull request (auto-merge). https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request. accessed 2026-12-19.
- S77. GitHub Docs: About delegated bypass for push protection. https://docs.github.com/en/code-security/secret-scanning/using-advanced-secret-scanning-and-push-protection-features/delegated-bypass-for-push-protection/about-delegated-bypass-for-push-protection. accessed 2026-12-19.
