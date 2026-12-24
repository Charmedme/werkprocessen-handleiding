# Kanban: work process for a team of 1-9 people with Claude Code agents

Process id: `kanban`. Machine model: `process.json` (same folder; layers 2 and 3). Date: 2026-12-19. Revised after validation.md (marks "VAL-FIX: F-xx") and after test-report.md (marks "TEST-FIX: <case id>").
Rule tags: `[Sn]` = a source of the list at the end. `DESIGN: <reason>` = a decision of the plugin design, not of a source. `ALIGN: <rule>` = a change that follows `../common/common.md` (rules A-L). Term changes in the whole file (ALIGN: G7, G8, G9, H): the old word "ledger" is now "decision log"; the old skills "replenish" and "flow-review" are `work-process:cycle` (modes plan and review); the item type "incident" is "hotfix"; the old word "reopen" is `return`; the old word "approve" with a key is gone (solo path E). An item that the autonomous process hands over (ALIGN: handover, K3): a ready item that is not eligible (autonomous T2b) enters Ready for development with no new P3, and a request that autonomous T2 hands over at intake starts in Backlog with its records; P1 and P3 are not asked again when the requester is the SRM or the deputy and the spec is unchanged (ALIGN: K4).

## Layer 0: the shared front (ALIGN: handover, 2026-12-19)

This process uses the backlog process and the hand-over of the 5 work processes unchanged. The reference is ../common/backlog-process.md (request to ready), ../common/handover.md (the one transition "Ready for development", id handover-ready), and ../common/roles.md (the role catalogue). For Backlog, Refining, Ready, and the transitions B1-B7 and handover-ready, those files and this layer replace the older text of the layers below. The own part of this process starts at the pull.

What changed in this process:
- Options is now named Backlog (the pool of options).
- Ready is now "Ready for development": approved by the SRM, not committed. An approved item no longer waits in Refining for the replenishment.
- New state Next (id committed): the commitment point and the old limit of Ready. The SRM commits at replenishment (T2: Ready -> Next). A member pulls from Next (T6).
- Where older text below says "Ready" for a committed item, read "Next". Cycle time starts at the entry into Next.
- A returned item (T31, T32) enters Refining also over its limit (before: it waited with a flag when Refining was full).

### 0.1 The shared states and transitions (the same in each process)

| State (id) | Limit in this process |
|---|---|
| Backlog (backlog) | none |
| Refining (refining) | 3 |
| Ready for development (ready) | none on entry; maximum 3: no new refinement (B1) starts at or above it |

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
| T1 | B1 |
| T2 | handover-ready + T2 |
| T3 | B2 |
| T4 | B3 |
| T5 | B4 |

### 0.3 The pull, the way back, and the expedite exception (own transitions)

- The pull: E1 Replenishment, then the pull of a member. Who: the SRM (role id po) commits; a member pulls. Commitment point: entry into Next (state committed). Human stop: P4 batched. Each pull runs readycheck.py again.
- The way back (../common/handover.md section 4): T31, T32, each to Refining, also over its limit; the way into Ready is handover-ready again.
- The expedite exception (../common/handover.md section 5): T15, from Backlog, by the incident owner.

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| T2 | Ready for development -> Next (committed) | Replenishment (cadence or trigger): the SRM commits ready items into Next (ALIGN: handover: the ready approval moved to handover-ready) | PO | readycheck.py exit 0 again (the item can be days old); decision line 'commit <key>' typed by the SRM (decision log); class of service set; Next below WIP limit | [enforced] movecheck.py --to committed via the PreToolUse hook: decision log line of the SRM, readycheck.py, class, WIP of Next |
| T6 | Next (committed) -> In progress (Design and Build) | A member has capacity (personal and team limit) and pulls the first item by the pull order | member | member named as assignee; In progress below team WIP limit; personal WIP over 2 gives a warning only until the first flow review (DESIGN F-20); first item by pull order, or a reason in the start comment; an agent writes T6 only after the member's yes to the board 'next' proposal in the session; an unattended run does not pull (TEST-FIX: C21) | [enforced] PreToolUse hook on the tracker write runs movecheck.py --to in_progress (team WIP, pull order); exit 2 blocks; a move by Bash CLI is checked best-effort; a move in the tracker UI is not checked |
| T15 | Backlog -> In progress (Design and Build) | Production is harmed now: the incident owner expedites; the SRM is told after | incident_owner | decision line 'expedite <key>' typed by the incident owner (it also approves the push of the hotfix bug draft); at most 1 expedite item on the board; a second one only with a typed 'expedite <key> over <first key>' of the incident owner, reviewed in E4 (DEFAULT (owner may change): S1 explicit exceptions; TEST-FIX: C20); hotfix route in the flow file | [enforced] movecheck.py --to in_progress --class expedite: decision log line, expedite count <= 1 (expedite may pass the WIP limit); a second expedite needs the 'over <first key>' line (TEST-FIX: C20) |
| T16 | Next (committed) -> Removed | The SRM decommits an item | PO | decision line 'remove <key> <reason>' typed by the SRM (decision log) | [enforced] movecheck.py --to removed: decision log line of the SRM with a reason |
| T22 | Next (committed) -> Next (committed) | The item cannot move: waiting for a person, an answer, or an external system (in Next) | member | reason class and the named person or system | none |
| T23 | Next (committed) -> Next (committed) | The blocker is solved | member | blocker solved | none |
| T30 | In progress (Design and Build) -> Next (committed) | The member puts a started item back (higher class needs the slot, or a long block) | member | decision line 'putback <key>' typed by the member, SRM told in the comment | [enforced] movecheck.py --to committed: decision log line, WIP of Next (ALIGN: handover) |
| T31 | Next (committed) -> Refining | The spec changes after commitment (a PO answer changes a rule) | PO | decision line 'return <key> <reason>' typed by the SRM; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | [enforced] movecheck.py --to refining: decision log line, WIP |
| T32 | In progress (Design and Build) -> Refining | The build finds the item larger than the SLE (size large or route up): split | member | decision line 'return <key> <reason>' typed by the member; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | [enforced] movecheck.py --to refining: decision log line, WIP |

### 0.4 Roles and stops

| Role id of this process | Role of ../common/roles.md |
|---|---|
| po (Service request manager) | product-owner |
| sdm (Service delivery manager) | flow-lead |
| member (Team member) | software-engineer |
| reviewer (Reviewer) | software-engineer (reviewer hat) |
| release_approver (Release approver) | release-manager |
| team (Kanban system members) | all people of the team |
| agent (Claude Code agent session) | agent |
| incident_owner (Incident owner) | sre (incident owner hat) |
| designer (Designer) | ux-designer |
| tech_lead (Tech lead) | tech-lead |

The stops P1, P2, and P3 are those of ../common/backlog-process.md section 10 and ../common/handover.md section 7. In the stop table of this file: H1 = P1; H2 = P2, P3. The count for one small item does not change: P1 and P3 before the pull.

Check: processcheck.py gives 0 errors and 0 warnings on process.json after this alignment. The files before it are process.md.pre-handover.bak and process.json.pre-handover.bak.

## Layer 1: outline

**Purpose.** Optimise the flow of value: visible states, explicit WIP control, pull on a capacity signal, explicit policies, an SLE, and the four flow metrics [S1]. The process adds the team level (board, WIP, cadence, metrics) on top of /flow, which does the work on ONE item through Know, Story, Design, Build, Verify, Release, Learn [S22].

**Choose it when:**
- Work arrives continuously and with mixed types (bugs, chores, small features, incidents) [S2 classes of service].
- The team wants no fixed iterations: Kanban needs no roles, events, or timeboxes [S1; S2 p.4].
- The team wants to start from what it does now and change by small experiments [S2 change principles]. A team may merge default columns when each policy of 2.2 still has a place. VAL-FIX: F-12 (DESIGN: the 8 states are the /flow default, not a rule of Kanban; S2 "start with what you do now").
- A solo developer: the minimum is a board, a WIP limit, policies, an SLE, and the metrics; no meeting is required [S1].

**Do not choose it when:**
- The organisation needs a fixed commitment per iteration or a sprint goal. DESIGN: Kanban has no iteration [S1]; Scrum or Scrumban gives one. VAL-FIX: F-19.
- The team will not limit WIP: a board without WIP control is not Kanban [S1 "must explicitly control"; S10].
- Most work is one large feature with a fixed scope and date. DESIGN: the SLE needs items of similar small size [S12].

**Roles (hats; one person can wear more than one)** [S3: two emerged roles; S1: "Kanban system members"]:
- SRM, service request manager (product owner hat): order, commitment, class of service, discard.
- SDM, service delivery manager (flow hat): Kanban meeting, blockers, flow review.
- Member: pulls items; the accountable person of each pulled item (DESIGN: one name per item, so the brief can name who decides).
- Reviewer: approves the pull request; not the author [S11].
- Release approver: Go for production [S22 D10].
- Incident owner: expedites an incident and decides fix or rollback; the SRM is told after [S22 3.2 hotfix]. VAL-FIX: F-07.
- Designer and tech lead: hats for the Design gates inside In progress ("Approved:", "Accepted:") when the flow file names ux or design [S22 stage 3]. VAL-FIX: F-07.
- Agent: prepares, does, checks; writes a move only when movecheck.py finds the person's decision line (DESIGN: the agent must not be the source of a decision; VAL-FIX: F-01, F-19).

**Cadence** [S2 PDF p.14; S3 cadences 5 and 6 are the baseline]: Replenishment weekly plus on trigger; Kanban meeting daily (solo: a brief at session start); Flow review every 2 weeks; release planning is async in the release record.

**Board:** Backlog | Refining (3) | Ready for development | **commitment point** | Next (= members) | In progress (members + 1) | In review (2) | Ready to release (2) | Done; plus Removed. Blocked is a flag on the card in every state between Refining and Ready to release, not a column [S2 blocker; S13]. VAL-FIX: F-09a. ALIGN: handover: Backlog, Refining, and Ready for development are the shared states; Next is the old committed Ready.

```mermaid
flowchart LR
  %% ALIGN: handover: the shared front B1-B7 and handover-ready, then the pull of this process
  O[Backlog] -->|B1 P1 on record, Refining has room| RF[Refining]
  RF -->|handover-ready PO: ready key| RD[Ready for development]
  RF -.B2 park.-> O
  RF -.B4 split or remove.-> X[Removed]
  O -.B3 remove.-> X
  RD -.B5 rule changed, gap, stale.-> RF
  RD -.B6 park.-> O
  RD -.B7 remove.-> X
  RD -->|T2 SRM commits at replenishment| NX[Next: committed]
  NX -.T31 spec changed.-> RF
  NX -.T16 decommit.-> X
  O -->|T15 incident owner expedites| IP
  NX -->|T6 member pulls on capacity| IP[In progress: Design + Build via /flow]
  IP -.T30 put back.-> NX
  IP -.T32 too big.-> RF
  IP -->|T7 final gate yes, checks green| RV[In review]
  RV -.T8 changes.-> IP
  RV -.T34 pipeline fails: flag rolled back.-> RV
  RV -->|T9 non-author approves, merges / T33 solo| RL[Ready to release]
  RV -->|T11 merge = release| D[Done]
  RL -->|T10 Go, post-deploy green| D
  RL -.T12 rolled back: flag, new linked bug.-> RL
  IP -.T17 abandon.-> X
  RV -.T28.-> X
  RL -.T29.-> X
  IP -->|T18 spike Verdict| D
```

**Human stops for one small story: 5 per item (P1, P3, P5, P9, P10); the commit (P4) and the Go (P11) are batched and counted apart, with their rhythm; plus 1 (P2) when refine has questions.** ALIGN: J3, J4. VAL-FIX: F-02 (option A: the refine approval stays its own message, per item [S23 refine.md step 6]; replenishment asks only the commitment). See the stop table 2.5. TEST-FIX: SC2, SC5: add 1 stop for each PO question during the build (the member approves the comment text [po-questions.md step 4]) and 1 `pr <key>` for each return from review (T8). The stops sit at the goal, the commitment point [S2], the plan, the pull request, the merge by a non-author [S11], and production [S20; S22 D10]. Status moves and template comments need no stop: a move that executes a typed decision goes with it, movecheck.py checks it, and other posts wait for one batched yes (ALIGN: F2, F3). No source gives a best number of stops; S15 advises against prescribed interaction patterns, so it is not cited as support (VAL-FIX: F-19).

## Layer 2: mechanics

### 2.1 Events

| Event | Cadence, timebox | Inputs | Outputs and where | Who decides | Preparation |
|---|---|---|---|---|---|
| E0 Define the workflow | once at setup; again after an adopted change; 30 min | defaults of this model | `## Process` in .claude/rules/delivery.md; tracker checklist; line in docs/process/policy-log.md | team jointly [S1; S2 "agreed jointly"] | work-process:process-setup (new), started by dev-setup:setup |
| E1 Replenishment | weekly, and when Next drops below half its limit; 30 min [S2 PDF p.14 "weekly or as needed"; DESIGN: trigger] (ALIGN: handover: the commit moves ready items from Ready for development into Next, T2) | the items in Ready for development (spec:ready, handed over by handover-ready), "## Found" drafts for the push approval (TEST-FIX: SC3), Next room, throughput | decision log "commit" lines; rank and class (tracker); c_commit; block in docs/process/replenishment.md | SRM [S3 cadence 5] | work-process:cycle (mode plan) (new): pack of refined items; one question "Commit which, in which order, which class?" |
| E2 Kanban meeting | daily; 15 min; solo: brief at session start [S2 PDF p.14; S1 no meeting needed] | board snapshot, move log, blocked flags | blocked flags, "who can help" lines in c_blocked; move-log mismatches | members; SDM escalates [S3] | work-process:board (new): walk right to left [S2 glossary Kanban Meeting] |
| E3 Release planning | async, on demand: Ready to release at its limit, or a fixed date due [S3 cadence 7] | merged items | docs/releases/<id>.md: scope, rollback, Go | release approver | delivery-flow:prepare-release (planned). VAL-FIX: F-20d (no meeting: DESIGN, the record is the agenda) |
| E4 Flow review | every 2 weeks; 60 min [S2 PDF p.14 "biweekly or monthly"; S3] | move log, metrics, decision log, Learn items, final-gate miss proposals | docs/process/reviews/<date>.md; adopted changes in policy-log.md with an ADR; improvement items in Backlog | team adopts; SRM orders [S1 third practice] | work-process:cycle (mode review) (new) with flowmetrics.py |

### 2.2 States, policies, WIP

Start point = commitment (entry into Next, T2; ALIGN: handover, common.md C8: before, the entry into Ready); finish point = Done [S1; S2 commitment point, system lead time]. DESIGN: queue time in Next counts; time in Ready for development is before the commitment and does not count (open question 1). After a reopen (T31) the first commitment stays the start point, and flowmetrics.py counts the days of the reopen as blocked time (DEFAULT (owner may change): S2 commitment point: the customer waits from the first commitment; TEST-FIX: SC18).

| State | WIP default | Entry policy | Exit policy | Owner |
|---|---|---|---|---|
| Backlog | none | A new request: a flow file with "**Board:** backlog", or a tracker item that a person made (spec:draft) [ALIGN: handover]; A parked item (B2, B6), or an item that a rule of the process sends back; It is an option: no commitment, and the PO can remove it at no cost [BP2] | B1 to Refining: P1 on record, Refining below its limit, Ready below its maximum; B3 to Removed: only the PO, with a reason; A hotfix leaves by the expedite transition of the process (handover.md section 5) | PO |
| Refining | 3 | B1 from Backlog; B5 from Ready; the way back from development (handover.md section 4), also over the limit [ALIGN: handover]; The flow file has the route line and the Grill 1 answers or the skip line | handover-ready to Ready: the contract of handover.md section 2 (readycheck.py exit 0) and the "ready <key>" of the PO; B2 to Backlog (park, or 3 refine rounds with open questions); B4 to Removed (split or remove); A feature or an epic leaves by the parent transition of the process | PO |
| Ready for development | none on entry; maximum 3 for the start of refinement | The first time only by the transition handover-ready [ALIGN: handover]; Back from the pull state of the process when nobody started the item (the reverse of the pull, for example the end of a Sprint): no new approval, and readycheck.py runs again at the next pull; The contract of handover.md section 2 is true; nobody started; the process has not pulled the item yet | The pull of the process (handover.md section 6); readycheck.py runs again at the pull; B5 to Refining (a rule changes, a gap, or a stale record); B6 to Backlog (park); B7 to Removed | PO |
| Next (committed) | 3 | Commitment point: the SRM commits a ready item at replenishment (T2); movecheck finds the "commit <key>" line of the SRM in the decision log [S2 commitment point; S3 cadence 5] (ALIGN: handover: before, this was the state Ready); Next below its WIP limit (default = number of members) [S1 WIP control; DESIGN F-04]; readycheck.py exit 0 again at the commit | A member pulls the first item by the pull order when the team limit of In progress allows it; personal WIP over 2 gives a warning only [S1 pull on capacity signal; S2 classes of service; TEST-FIX: SC8]; Decommit only by the SRM, with a reason [DESIGN: the commitment is the SRM's] | PO |
| In progress | members + 1; personal 2 = warning only (VAL-FIX: F-20c, DESIGN: no source; measure first) | named assignee; team room; expedite is the explicit exception [S1; S2] | final gate yes and checks; put back (T30); too big (T32); abandon (VAL-FIX: F-09b) | member |
| In review | 2 for the team | PR with c_review; room. A finished item that waits for room stays in In progress with blocked reason `review` (VAL-FIX: F-09f) | non-author approval, enforced only with verified branch protection [S11]; solo row T33; changes; pipeline failure: flag `rolled back` (T34) or revert (T28) (ALIGN: D4); stop (T28) | reviewer |
| Ready to release | 2 (DESIGN: merged work that waits is WIP) | merged; Release mode prepare [S22 D10] | Go and green post-deploy check; a failed check: flag `rolled back` (T12) or revert (T29) (ALIGN: D4); stop with revert (T29) | release approver |
| Done | none | in production with a green post-deploy check, or a spike Verdict; results comment; flowstate check --final without learn | none; a finding is a new option [S22 loop 6] | SRM |
| Removed | none | SRM decision log line with a reason | none; counted, never deleted [S13] | SRM |

**WIP and SLE (ALIGN: C1-C6; this replaces the formula of VAL-FIX: F-04, F-18).** The WIP limits are starting values per person (Refining 3, Ready for development maximum 3 for the start of refinement, Next = members, In progress = members + 1, In review 2, Ready to release 2; ALIGN: handover), with the label "starting values, calibrate at the first flow review". The SLE is the 85th percentile of the cycle times of at least 20 finished items when history exists [S1]; else the team gives "85% in N working days" as a labelled best guess, which S1 allows ("85% in 8 days" is only the example of S1). Setup asks no expected throughput and computes nothing. Little's Law [S13] is a measurement check after a finished period only (2.4).

Board policy rules:
1. Pull, never push: start an item only when its column has room [S1; S2 pull signal].
2. Only expedite may pass a limit [S1 explicit exceptions; S2 p.9]. T30 needs room too (VAL-FIX: F-06). TEST-FIX: SC5, SC16, SC18: each back move (T8, T30) needs room in its target column; without room the item stays in its column with the blocked flag (review for T8; technical for T30) and the brief names it first. T12 and T34 keep the item in its state, so they need no room (ALIGN: D4). ALIGN: handover: T31 and T32 go to Refining also over its limit, and no new B1 starts until Refining is under it (handover.md section 4). T9 needs room in Ready to release: at the limit the reviewer approves and holds the merge, the item stays In review with blocked reason `review`, and the limit starts E3.
3. Blocked items keep their column, age, and WIP slot; reason classes po-answer, review, external, technical [S2 blocker; S13; DESIGN: classes for blocker clustering, S3].
4. Aging marks at 50% and 100% of the SLE days of the item's class (DESIGN).
5. Size: the route test of 2.2 [S12 "longer than a week is too big"].
6. Agents: an agent writes a move only when movecheck.py passes and, where the table says so, the person's decision line exists; an agent never merges and never deploys without the ask prompt (DESIGN: the decision must come from the person; S22 D4).
7. Policy changes: only the team, in E4 or ad hoc, recorded in policy-log.md [S1; S2].
8. Bug found during the work: keep the /flow question "in this run or a new item?" [S22 loop 7]; recommended answer: in this run when it breaks a rule of the item, else a new option with "found-in: <key>", and the item gets blocked reason `external` when the bug stops it. VAL-FIX: F-22. Until the SRM approves the push, the bug-item draft waits in the flow file of the found-in item under "## Found", and the next replenishment pack shows it for the push approval (DEFAULT (owner may change): backlog-push SKILL.md:47 "Never create items without the approval of a human"; place: DESIGN; TEST-FIX: SC3).
9. Learn: Done does not wait for Learn. A measure to read later or a postmortem becomes a Learn option ("Learn: <measure> for <key>", "Postmortem <key>" with docs/postmortems/<key>.md) owned by the SRM or the incident owner; E4 reviews them. VAL-FIX: F-05 (DESIGN: an open Learn step would inflate cycle time and break the SLE). Default applied: one deputy per hat for the SRM, the reviewer, the release approver, and the incident owner (K2, 2.6).
10. Failed post-deploy check (ALIGN: D1-D6; this replaces "back to In progress" of VAL-FIX: F-06): the release approver or the pipeline rolls back, never the agent. The item is not Done [S1 finish point]; it keeps its state with the blocked flag `rolled back` (T12, T34), and a new linked bug with "source: <key>" fixes the cause [S22 loop 6]; the next Go covers both, and the two count as one item in the column. The rollback starts E1 for the linked bug (class fixed date; expedite when production is still harmed). With `rollback <key> revert` the revert pull request merges and the item goes to Removed (T29, T28). No other Go while the flag is on. Default applied: a second expedite only with `expedite <key> over <first key>`, reviewed in E4 (2.3, T15).

### 2.3 Classes of service and pull order

| Class | Use | Policy |
|---|---|---|
| Expedite | production is harmed now (hotfix; A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item (D12). Intake: a user report, taken in by the service desk or another person.) | at most 1 on the board (DESIGN: keeps Little's Law usable [S13]); a second one only with a typed `expedite <key> over <first key>` of the incident owner, and E4 reviews each such case (DEFAULT (owner may change): S1 allows explicit exceptions to the WIP limit; production harm cannot wait; TEST-FIX: C20); passes WIP limits [S2]; skips Refining and Ready; still 1 review, 1 approval, Go [S22 3.2]; own SLE |
| Fixed date | a due date with a cost after it | pulled first when today >= due date - SLE days (DESIGN) [S2; S3] |
| Standard | most stories and bugs | replenishment order [S2; S3] |
| Intangible | refactor, upgrade, tech debt | 1 slot of In progress kept for it when no fixed date is at risk (DESIGN) [S3] |

Pull order: expedite, fixed date at risk, standard by rank, intangible in its slot. Another pick needs a reason in c_start (DESIGN). SLE per class and per type (chore may differ), each from the formula and later from data. VAL-FIX: F-13 (S2: classes set their own service level expectation).

### 2.4 Metrics

One history source for all trackers: the move log docs/process/moves.jsonl that work-process:move appends (item, from, to, time, actor); `.gitattributes` sets merge=union for it. The daily brief compares the log with the tracker state and reports each mismatch (a move made in the tracker UI). VAL-FIX: F-08 (DESIGN: tracker history is unverified for GitHub, GitLab, Linear). ALIGN: G6. Metrics come from the log, never from self-report [S19 "self-reports can be quite unreliable"].

| Metric | Definition | Source |
|---|---|---|
| WIP | items from Next to Ready to release (ALIGN: handover) | S1 |
| Throughput | items into Done per week | S1 |
| Work Item Age | days from commitment to today | S1 |
| Cycle Time | days from the first commitment to Done (= KU system lead time; not Jira or Azure "lead time"); TEST-FIX: SC18 | S1; S2; S6 |
| SLE | per class: the 85th percentile of at least 20 done items (DESIGN: 20); before that a labelled best guess (ALIGN: C1-C3) | S1 |
| SLE hit rate | share of done items within their SLE | S1 |
| Little's Law check | avg WIP / avg throughput against avg cycle time; a flow review question, never a gate (VAL-FIX: F-14) | S13 |
| Removed after commitment | items that left Next or later to Removed (VAL-FIX: F-14; ALIGN: handover) | S13 |
| Blocked time | blocked days per reason class | S3 |
| Review wait | age in In review (DESIGN: age per state) | S1 |
| CFD | items per state per day | S2; S6 |
| Human stops per item | decision log lines for the item | S22 |

### 2.5 Human stops: who, sees, decides, proof (VAL-FIX: F-07, F-02)

| Stop | Step | Person | Sees | Decides | Proof | Applies |
|---|---|---|---|---|---|---|
| H1 (P1) | B1 | SRM | route line and grill-goal questions with recommended answers (session) | `ok`, answers, `skip`, `route` | A1 SOFT: flow file "## Decisions"; no move depends on it (TEST-FIX: SC1) | each item; a hotfix starts at P12 |
| H2 (P2, P3) | handover-ready (ALIGN: handover) | SRM (PO hat) | refine questions (0-1 message); then, in a message of its own, the exact item text or the changes, the readycheck.py result, the signals, and the push summary of a new item | answers; then `ready <key>`, `change`, `split`, `park`, or `remove <key> <reason>` | the strongest source of the project (common.md A7): A3 HARD with a Jira condition or a bot account; else A1 SOFT (decision log); refine sets the label spec:ready | each story, bug, chore, and spike; P2 only with a gap |
| H3 (P4) | E1, T2 | SRM | replenishment pack of ready items: each item in 3 lines, size, risk, class proposal, Next room (ALIGN: handover: the ready approval is H2, not this stop) | `commit <keys>`: which items, order, class (one message for all) | A1 SOFT: decision log "commit"; rank, class; replenishment.md | batched: weekly and on trigger |
| H4 (P5; P6, P7) | T6 | member (tech lead at large; designer when UI) | size line, scenarios, grill-tech questions (one message) | `ok`, answers, `change`, `return`; `design <key>` by the designer or the tech lead | A1 SOFT for the plan (no move depends on it); decision log `design <key>` for the design approvals that T7 checks (TEST-FIX: SC1). Unattended run (ALIGN: A9): a build answer sheet counts as H4 only when the member committed it for that item key before the run (git author = member); the run never pulls (T6) and never opens a pull request (T7) without a typed line (DEFAULT (owner may change): safest choice; build references/spec.md:80; TEST-FIX: C21) | small, medium, large; not patch |
| H5 (P9) | T7 | member | report under 250 words | `pr <key>`, `change`, `return` | A1 SOFT: decision log "pr"; c_review; H6 follows | each item; again after each T8 |
| H6 (P10) | T9, T11 | reviewer | pull request with description and CI (git host) | approve or request changes (host) | A2 HARD with verified branch protection; else SOFT | each item; solo: the agent-review check and the own merge (T33) |
| H7 (P11) | T10 | release approver | release record: scope, rollback, check | `go <key or release>`, `no-go`; later `rollback <key> [revert]` | A2 HARD with an environment approval; mode prepare: decision log "go" (A1 SOFT) plus the ask prompt on deploy (A5: HARD gate, no record of who) | batched per release; not in pipeline mode |

Other stops (ALIGN: J2): P12 `expedite <key>` of the incident owner (T15); P13 the flow review (E4); P14 `remove`, `split`, `park`, `putback`, `return` (B2-B4, B6, B7, T16, T17, T28-T32); P15 the Learn options (rule 9). Pipeline mode drops H7 (T11). Solo (ALIGN: E2-E5): H6 becomes the required check agent-review plus the own merge of the member (T33), the Go is the human check, and mode pipeline is refused.

### 2.6 Proof of a human decision (the agent must not write "Approved:" or "Go:" itself)

VAL-FIX: F-01. Checked against S16 and S17 (setup research-A sections 5 and 12):

| Source of proof | Verdict | Why (source) |
|---|---|---|
| (a) UserPromptSubmit hook records the typed prompt | SOFT (ALIGN: A1; the text said "HARD against the model") | The harness gives the hook the `prompt` field "containing the submitted text" [S16]; the model cannot create a prompt. But the hook also fires on a /loop tick, a background subagent report, and a message from another session [S16], and no field tells them apart; the input has no user identity (setup research UNVERIFIED-1), so the decision log records the session and the git user, which anyone can set. The file .work-process/decisions.jsonl is git-ignored and in reach of Bash; deny rules on Edit and Write protect it against those tools only [S17]. Use: an audit record and a guard against agent mistakes. |
| (b) PR approval by a user who is not the author, with branch protection | HARD, server side | The git host refuses the merge; S11 names approval by someone other than the author. The branch protection docs are not in the research, so setup verifies the rule through the host API before it calls the check HARD; else "convention" (VAL-FIX: F-11). |
| (c) Tracker comment or transition by the person's account | SOFT | The agent's tracker MCP server usually runs with the person's own token, so the actor in the history can be the agent. Proof only when the agent uses a separate bot account (ALIGN: A3); tracker history is unverified for 3 trackers (F-08). Not used by default. |
| (d) AskUserQuestion answer | SOFT | The model chooses to ask; `askUserQuestionTimeout` lets "Claude proceed on its own judgment"; a PreToolUse hook can supply `answers` [S16; setup research 2.4]. Use it to show choices, not as proof. |
| (e) Permission ask rule on a command | HARD human gate, no record of who (ALIGN: A5: a gate, not a proof source) | "Tools matched by an explicit ask rule" are never auto-approved [S17]; in `dontAsk` mode or with `permissions.denyInsteadOfPrompting` the call is denied [S17] (VAL-FIX: F-16). |

Design (ALIGN: A1, A2, A7): (a) is the SOFT record for H1 to H5, H7, and the design approvals (TEST-FIX: SC1); the HARD proofs are (b) for H6 and, for H7, the environment approval where the host has one, plus the ask gate (e) on the deploy command. The decision words are the common vocabulary (ALIGN: H), typed by the person: `ok`, `skip`, `ready <key>`, `split <key>`, `park <key>`, `commit <keys>`, `design <key>`, `return <key> <reason>`, `putback <key>`, `pr <key>`, `go <key|release>`, `no-go <reason>`, `rollback <key> [revert]`, `expedite <key> [over <first key>]`, `remove <key> <reason>`, `verdict <key> <go|clarify|kill>`, `accept <key>` (`design`: designer or tech lead; T7 checks it, so the agent never writes "Approved:" or "Accepted:" itself; TEST-FIX: SC1). The hook writes one decision log line per match; movecheck.py accepts a move only with a matching line that is newer than the item's last move and whose git user is a person of that hat, or its named deputy, in `.claude/process.json` (ALIGN: A10, G1; DEFAULT (owner may change): DESIGN, safest choice; TEST-FIX: C19). The board brief names each item that waits for a person for more than 1 work day. The words cost no extra stop: they are the answer to the stop.

### 2.7 Git: branches, merge, hotfix, bug, and worktrees (round 3, 2026-12-20; ALIGN: D10)

The full rule table, with the owner decisions D4-D8 and source GIT, is in [git.md](git.md). In short: one branch `<type>/<key>-<slug>` for each item from an up-to-date main, an own worktree with its own port and test database for each agent or parallel item (D7), squash merge by a person (D4), main merged into an open pull request and never a force push by the agent (D5), and a tag at the Go.
A hotfix (T15) is fixed on main by a normal pull request; when Ready to release holds items without a Go, the fix is then cherry-picked with `-x` onto `release/<production tag>` and released from there (D6).
A bug goes through Ready as a bug item and is fixed on `fix/<key>-<slug>` with the test of the broken rule first; a bug found in the work is "in this run" (a commit on the same branch) or a new item (common L2).

## Layer 3: detail

### 3.1 Transitions

"Decides / writes": the person who decides, then who writes the move. Every move appends to the move log. Check mark: **E** = enforced by the harness or the server, **C** = convention. VAL-FIX: F-01(4). Hook = the PreToolUse project hook workguard.py, the only hook with `onFailure: "block"` (ALIGN: B2, B3, B5), which runs movecheck.py on the tracker write tools found at setup; a check "E hook: decision log" is a guard against agent mistakes, and the decision line itself is SOFT proof (ALIGN: A1); movecheck.py exits 0 = pass, 2 = block with the reason on stderr; "cannot run" also exits 2 with "CANNOT-RUN:" first, for moves that add WIP; moves to Removed or back pass with a warning. VAL-FIX: F-03 [S16: exit 2 blocks PreToolUse; other codes block only with onFailure block]. Minimum Claude Code v2.1.295 (v2.1.328 for mcp_tool hooks) [S16].

| Id | From -> to | Trigger | Decides / writes | Requires | Writes (where) | Check |
|---|---|---|---|---|---|---|
| B1 | Backlog -> Refining | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it (ALIGN: handover) | PO; the agent may do the move | P1 on record: "ok", answers, "skip", or "route <route>" of the PO; the split approval of the PO (B4) is the P1 of each child; Refining below its limit; Ready below its maximum, when the process sets one (backlog-process.md section 9) | state Refining; route line, Grill 1 answers or "grill-goal: skipped by <name> (<date>)" | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum |
| B2 | Refining -> Backlog | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions (ALIGN: handover) | PO; the agent may do the move | the decision of the PO, or the cap report of cycle.md | state Backlog; reason and the open questions | none |
| B3 | Backlog -> Removed | The PO declines or removes the item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO with a reason | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| B4 | Refining -> Removed | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | split: each child exists, pushed after the yes of the PO to the exact list, with a "split from" link; each child starts in Backlog; remove: the decision of the PO with a reason | state Removed (resolution split, or the reason); reason and the child keys | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO |
| handover-ready | Refining -> Ready for development | The PO answers "ready <key>" to the question "Is this item ready to build?" (ALIGN: handover) | PO; the agent may do the move | the contract H1-H8 of ../common/handover.md section 2 | spec:ready (by the refine pass); the item, created by backlog-push when it is new; "Approved: <name> (<role>, <date>, <proof reference>)" and the comment "Ready for development" with the spec fingerprint, the signals, and the links; state Ready; decision "ready <key>" with its proof reference | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process |
| B5 | Ready for development -> Refining | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process (ALIGN: handover) | PO; the agent may do the move | the reason; for a changed rule: the decision of the PO ("change <text>" or "return <key> <reason>") | state Refining; spec:draft when a rule changes; reason | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit |
| B6 | Ready for development -> Backlog | The PO parks a ready item ("park <key>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO | state Backlog; spec:draft; reason | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready |
| B7 | Ready for development -> Removed | The PO removes a ready item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO with a reason | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| T2 | Ready for development -> Next (committed) | Replenishment (cadence or trigger): the SRM commits ready items into Next (ALIGN: handover: the ready approval moved to handover-ready) (ALIGN: handover) | PO; the agent may do the move | readycheck.py exit 0 again (the item can be days old); decision line 'commit <key>' typed by the SRM (decision log); class of service set; Next below WIP limit | status Next; class of service; rank; commitment comment; line 'Committed: <name> (<date>)'; commitment list of this replenishment; time of the status change; decision line 'commit <key> [class] [rank]' (written by the UserPromptSubmit hook, read by movecheck) | [enforced] movecheck.py --to committed via the PreToolUse hook: decision log line of the SRM, readycheck.py, class, WIP of Next |
| B3, T16, T17 | Backlog (B3), Next (T16), In progress (T17) -> Removed (ALIGN: handover: B7 removes an item from Ready) | discard, decommit, abandon | SRM / agent | decision log "remove" with reason | status; c_removed | E hook: decision log |
| T6 | Next (committed) -> In progress (Design and Build) (ALIGN: handover: the pull) | member has capacity | member / agent | assignee; team room; pull order | status; assignee; c_start; run.md | E hook (MCP path); C for Bash CLI (best-effort guard) and tracker UI |
| T7 | In progress -> In review | final gate | member / agent | decision log "pr"; workcheck --final; speclock; 0 blocking; design approvals; room | status; PR link; c_review; run.md | E script + CI + hook |
| T8 | In review -> In progress | change request, CI red | reviewer / agent | recorded request | status; c_changes | none |
| T9 | In review -> Ready to release | approve and merge | reviewer merges / agent records | non-author approval | status; flow file "Merged: <sha> by <name>" | E branch protection when verified; else C |
| T33 | In review -> Ready to release | solo team (ALIGN: E2, E3) | member merges / agent records | required check agent-review green, 0 blocking findings; the own merge of the member, read from the host; Release mode prepare | status; flow file | E required check; weaker than a second person [S11] |
| T10 | Ready to release -> Done | Go, deploy, check | release approver / agent | decision log "go"; ask prompt on deploy; check green; flowstate --final (no learn) | status; c_results; release record; flow file link | E ask rule + hook |
| T11 | In review -> Done | pipeline mode | reviewer / agent | non-author approval; pipeline and check green | status; c_results | E branch protection; CI environment approval |
| T12, T34 | Ready to release, In review -> the same state | failed post-deploy check, rollback (ALIGN: D4a) | release approver or pipeline / agent | decision log "rollback" or pipeline record; a new linked bug with "source: <key>" | blocked flag `rolled back`; c_rollback; release record | E hook |
| T13-T14, T20-T27 | same state (Refining, Next, In progress, In review, Ready to release) (ALIGN: handover: T22 and T23 are in Next) | block, unblock | member / agent (also on a PO question) | reason class, waits-for | blocked flag; c_blocked | none |
| T15 | Backlog -> In progress (Design and Build) (ALIGN: handover: the expedite exception) | incident | incident owner / agent | decision log "expedite" (also approves the push of the hotfix draft); <= 1 expedite | status; class; assignee; c_start; flow file | E hook. VAL-FIX: F-09g |
| T18 | In progress -> Done (spike) | answer ready | SRM / agent | decision log "verdict"; Verdict in flow file; an ADR goes in its own docs pull request | status; c_results | E hook. VAL-FIX: F-09d |
| T28, T29 | In review, Ready to release -> Removed | stop | SRM / agent | decision log "remove", or "rollback <key> revert" after T34 or T12 (ALIGN: D4b); PR closed or revert PR merged | status; c_removed | E hook. VAL-FIX: F-09b |
| T30 | In progress (Design and Build) -> Next (committed) (ALIGN: handover: new states) | put back | member / agent | decision log "putback"; Next room (ALIGN: handover) | status; c_start note | E hook |
| T31 | Next (committed) -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | spec changes after commitment | SRM / agent | decision log "return"; no room needed in Refining (ALIGN: handover) | status; label spec:draft; c_return | E hook. VAL-FIX: F-09c |
| T32 | In progress (Design and Build) -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | build finds it too big | member / agent | decision log "return"; no room needed in Refining (ALIGN: handover) | status; c_return; flow file | E hook |

TEST-FIX notes on the table:
- SC1: T7 in a solo run: the agent pushes and opens the pull request after `pr <key>`. In a dev-team run the member pushes and opens it, because deliver-story says "Do not push and do not open a pull request. The human does that after G2." (dev-team/skills/deliver-story/SKILL.md:107); the agent then records the move with the PR link.
- SC5: T7 after T8: the pull request stays open; dev-flow:review-comments (dev-team:process-review in a team run) pushes the fixes and replies. The move back to In review needs a new `pr <key>` line, because movecheck accepts only a line newer than the last move (2.6).
- SC10, SC17 (ALIGN: D4-D6): after T12 or T34 the main branch holds the failed change. No Go and no pipeline release until the linked fix is merged (fix forward), or a revert pull request is merged with a non-author approval (then T29 or T28); else the next release deploys the failed change again [S1 finish point].
- C21: an agent writes T6 only after the member's yes to the board "next" proposal in the session (spec of work-process:board); an unattended run does not pull an item (default of open question 12).

Not allowed, by design: Backlog -> Ready for development or Next (ALIGN: handover: the one door into Ready is handover-ready, and the one door into Next is T2), any move out of Done or Removed (a new item instead) [S22 loop 6; S13].
Moves through Bash (`gh`, `az`, `glab`, `curl`) get a PreToolUse Bash hook that runs movecheck on known patterns: best-effort, so C. Moves in the tracker UI pass no hook [S16]; the brief reports them. VAL-FIX: F-01(3).

### 3.2 Comment templates (the agent fills each number from a command output [S19])

Facts live in one place; others link. VAL-FIX: F-20a, b.
- **c_commit:** `Committed by <SRM> on <date>. Class: <class>. Due: <date|none>. Rank: <n>. Spec: <link>.`
- **c_start:** `Started by <member> on <date>. Flow: docs/flow/<slug>.md. Branch: <branch>. Agent run: <yes|no>.` (+ reason when the pull order was not kept)
- **c_return:** `Back to <Backlog|Refining> on <date>: <reason>. Open questions or changed rule: <list>.`
- **c_blocked:** `Blocked on <date>: <po-answer|review|external|technical>. Waits for: <name or system>. Who can help: <name>.` Unblock adds `Unblocked on <date> after <n> days.`
- **c_review:** `Ready for review: <PR link>. Change: <3 lines>. Tests: <n of n> passed. Open blocking findings: 0. Risk: <low|high: reason>. Undo: <revert or steps>.`
- **c_changes:** `Changes requested by <reviewer> on <date>: <n> threads.`
- **c_results:** `Done on <date>. Release: <record link|pipeline run>. Merge: <sha>. Post-deploy check: <result>. Cycle time: <n> days (SLE <d>: within|over).` The flow file and the release record link to this comment.
- **c_rollback:** `Rolled back by <name> on <date>: <failed check>.`
- **c_removed:** `Removed by <SRM> on <date>: <discarded|split into K1, K2|duplicate of K|abandoned|stopped>.`

### 3.3 Tracker mapping

Each tracker limit is advisory or paid, so the WIP check is movecheck.py [S5 "red header"; S7 "does not restrict"; S8 Premium]. movecheck reads a board snapshot (.work-process/board.json: counts per column and per assignee) that work-process:move refreshes through the tracker read tool before each move; a snapshot older than 10 minutes blocks a move that adds WIP (DESIGN: the hook script has no tracker credentials). VAL-FIX: F-01(2, 4).

| State | Jira [S5] | Azure DevOps, Agile [S6] | GitHub Projects [S7] | GitLab Premium [S8] | Linear [S9] | Files |
|---|---|---|---|---|---|---|
| Backlog (ALIGN: handover) | Backlog (status category To Do) | New (Basic process: To Do), board column Backlog | Project field Status: Backlog | status Backlog (category To do) | Backlog (type backlog) | **Board:** backlog |
| Refining (ALIGN: handover) | Refining (custom status, category To Do) | New (Basic: To Do) + tag spec:draft, board column Refining | Project field Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| Ready for development (ALIGN: handover) | Ready (custom status, category To Do) | Scrum process: Approved; Agile and Basic process: New (To Do) + tag spec:ready, board column Ready | Project field Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| Next (committed) (ALIGN: handover) | Selected for Development | Scrum process: Committed; Agile process: Active (column Next) | Status: Next | Next (category To do) | Next (type unstarted) | **Board:** committed |
| In progress | In Progress | Active, column In progress | In progress | In progress | In Progress | in-progress |
| In review | In Review | Resolved, column In review | In review | In review (In progress) | In Review | in-review |
| Ready to release | Ready to release (custom) | Resolved, column Ready to release | Ready to release | Ready to release (In progress) | Ready to release | ready-to-release |
| Done | Done | Closed | Done, issue closed | Done | Done | done |
| Removed | Cancelled, resolution Won't do | Removed | closed as not planned | Won't do (Canceled) | Canceled | removed |
| Blocked | flag | tag `blocked` | label `blocked` | label `blocked` | relation "blocked by" | `**Blocked:**` line |
| Class | field | field (swimlane) | single-select field | label | label | `**Class:**` line |

Notes:
- TEST-FIX: C22. Files mode needs one Markdown file per item (backlog-push references/files.md "Ask once": `--split`, Markdown), in the folder that setup writes in `## Process` (`docs/backlog/`, ALIGN: G3); the file name is the key. A combined, HTML, or TXT export has no `**Board:**` line per item, so setup does not accept it. Template comments are dated lines under `## Log` at the end of the item file. The move hook matches `Edit|Write` on that folder and movecheck reads the changed `**Board:**` line (E for Edit and Write, C for Bash [S16]); the snapshot counts the `**Board:**` lines, so Files mode needs no read tool. A duplicate search is not possible (files.md).
- Files: the board state is a separate `**Board:**` line; `**Status:**` keeps `spec:draft|spec:ready` of backlog-push and refine [S23]. The spec labels stay `spec:*` in every tracker. VAL-FIX: F-10.
- Jira: only the right-most column counts as complete [S5]; company-managed template states are UNVERIFIED, so setup creates the custom states.
- Azure DevOps: Next (committed) maps to Committed (Scrum process) or Active (Agile process), so the Azure cycle-time widget starts at commitment (ALIGN: handover) [S6 cycle-time page]; one Completed state per type [S6].
- GitHub: redirect the built-in "merged -> Done" workflow to Ready to release [S7]; default Status options are UNVERIFIED, setup creates them.
- GitLab Free: Open and Closed lists and labels only [S8]; scoped labels UNVERIFIED.
- Linear: status type names are secondary (UNVERIFIED); Canceled and Triage are primary [S9]; no WIP limit known, so the hook is the only limit.
- Tool names for update and transition are not in the repo [S23 section 3]. Setup finds them with a tool search and writes a table "tracker, write tools, hook matcher (`mcp__<server>__.*` form, S16), read tool for the snapshot" into `.claude/process.json` (ALIGN: G1). VAL-FIX: F-01(2).

### 3.4 Plugin mapping

| Step | Skill | Status |
|---|---|---|
| E0 | work-process:process-setup; dev-setup:setup (row in questions.md:63-69) | new; change |
| E1, T2 | work-process:cycle (mode plan) | new |
| E2, T6 next | work-process:board | new |
| E3, T10, T12, T34 | delivery-flow:prepare-release (planned) | new |
| E4 | work-process:cycle (mode review); dev-docs:doc-adr | new; exists |
| B1, T15, T18 | delivery-flow:flow (planned: intake, grills, Know, hotfix, spike) | new |
| all moves | work-process:move | new |
| B2, T31 | product-flow:refine | exists |
| handover-ready, B5, B6 | product-flow:refine (spec:ready only after "ready <key>"); product-flow:backlog-push (a new item; push summary in the P3 message); work-process:move with readycheck.py (ALIGN: handover) | change; new |
| B4, T32 | product-flow:user-story (split trigger "larger than the SLE", story-rules.md:46); product-flow:backlog-push (class and rank, C3) | change |
| T6 | dev-flow:build; dev-team:deliver-story (large) | exists |
| T7 | dev-flow:build (final gate calls work-process:move); dev-team:deliver-story (after G2 the member opens the PR, then work-process:move; TEST-FIX: SC1) | change |
| T8 | dev-flow:review-comments; dev-team:process-review (team runs; TEST-FIX: SC5) | exists |
| T15 | product-flow:bug-item (hotfix form) | change |

Specs of the new parts (plugin name `work-process` is a placeholder):
- **work-process:move.** One tracker move with its policy. Input: key, target state. Steps: refresh the board snapshot, run movecheck.py, write status and fields, the template comment, the move-log line. Refuses merge and deploy.
- **movecheck.py** (standard library). Input: `.claude/process.json` (ALIGN: G1), the snapshot, the decision log, the move. Output: findings; exit 0 pass, 2 block (reason on stderr). Checks: WIP of column (person: warning), expedite count, entry policy by item type, decision log line (word, key, hat, newer than the last move), pull order.
- **decisionlog.py** (UserPromptSubmit project hook; fail open, no `onFailure`; ALIGN: B1, B2): matches the decision words of 2.6 and appends the decision log line; a log error prints a warning and never blocks a prompt.
- **work-process:board.** Brief of at most 25 lines, right to left: WIP per column, blocked items with days and reason, aging marks, items waiting for a named person, move-log mismatches; "next" proposes the first pullable item and starts `/flow <key>` after the member's yes.
- **work-process:cycle (mode plan).** Pack of items with spec:ready (or chore and spike checks): 3-line summary, size, risk, class proposal, due date; one question; after the typed `commit` line, T2 for each item and a block in replenishment.md. Never commits without the line.
- **work-process:cycle (mode review).** docs/process/reviews/<date>.md with the metrics of 2.4 from flowmetrics.py, the Learn items, at most 3 experiments with a measure and an end date; a change is adopted only with the team's yes and goes to policy-log.md with an ADR.
- **flowmetrics.py.** Input: the move log. Output: the metrics of 2.4 as a table and JSON; unit tests with fixed logs; removed and expedite items counted apart.

**Delivery order** (VAL-FIX: F-23): the process needs /flow phase 1 (flow, flow file) [S22 D12]. Order: (1) movecheck.py, decisionlog.py, work-process:move with Files mode; (2) board and replenish; (3) process-setup and the dev-setup row, after the /flow wizard (phase 2); (4) prepare-release (plan phase 4) for T10, T12, E3; (5) `work-process:cycle` (mode review) and flowmetrics.py after 20 done items; (6) the skill changes of 3.4 in the plan's shared batch (phase 3).

## Layer 4: setup

/setup asks once, in one message, only the missing facts, each with a recommended answer; it shows the lines and writes after the approval; it never overwrites [S23 section 8].

| No | Question | Recommended answer |
|---|---|---|
| K1 | Work process? | Kanban when work arrives continuously and the team wants no iterations |
| K2 | Names and git users per hat: SRM, SDM, members, reviewers, release approver, incident owner, designer, tech lead; one deputy each for the SRM, the reviewer, the release approver, and the incident owner | solo: your name for each hat; review row T33 (DESIGN: no second person; weaker than S11). Deputies: DEFAULT (owner may change): safest choice, a named person stays at each stop; no source gives a deputy rule (DESIGN); TEST-FIX: C19 |
| K3 | Tracker; existing states read first; proposed mapping of 3.3; columns may merge (F-12) | the mapping of 3.3 |
| K4 | WIP limits (starting values per person; no throughput question, ALIGN: C2, C5) | Refining 3, Ready for development maximum 3, Next = members, In progress = members + 1, Review 2, Ready to release 2 (ALIGN: handover), with the label "starting values, calibrate at the first flow review" |
| K5 | SLE per class and type | the 85th percentile of at least 20 finished items when history exists; else the labelled best guess of the team; expedite and chores own rows (F-13; ALIGN: C1-C3) |
| K6 | Classes of service | all four; expedite at most 1 |
| K7 | Cadence | replenishment weekly plus trigger; daily (solo: brief); flow review every 2 weeks |
| K8 | Release mode | prepare and stop at the release approver [S22 D10]; pipeline with continuous deployment; solo: prepare only (ALIGN: E3) |
| K9 | Tracker posts | `ask` (ALIGN: F1-F5; the text said `auto`, VAL-FIX: F-21): a move that executes a typed decision goes with it; an agent move without a decision in the turn (B1, T13, T14) and the posts of the brief go in one batch after one yes; the results yes rides with the Go; `auto` is an opt-in for status and results; new items always ask (backlog-push rule) [S22 6.1] |
| K10 | Hard checks (list below) and the Claude Code version | the defaults below; v2.1.295 or later |

Files and settings it writes (ALIGN: B9, G1, G2, G5): `.claude/process.json` (the machine values: people and git users per hat, states with vendor names, WIP, SLE with its basis, classes, cadence, release mode, tracker tool table) and its checked mirror `## Process` in .claude/rules/delivery.md [S22 D5]; `.claude/settings.json` (project hooks and permission rules) [S16; S17]; the hook scripts in `.claude/hooks/` and the CI scripts in `.dev-flow/` [S22 6.3]; `docs/process/` (replenishment.md, policy-log.md, reviews/, moves.jsonl) and `.gitattributes` merge=union for moves.jsonl; `.work-process/` in .gitignore (decisions.jsonl, board.json, move token); a tracker checklist (states, columns, limits, GitHub merge automation). DESIGN: setup does not change the tracker workflow [S23 section 8].

| Check | Mechanism | E/C | Default |
|---|---|---|---|
| WIP and entry policy on moves by Claude | PreToolUse project hook workguard.py on the tracker write tools, `onFailure: "block"` [S16] (ALIGN: B2, B5) | E for the MCP path; C for Bash CLIs and the UI | on when a tracker tool is found |
| Decision log | UserPromptSubmit hook decisionlog.py, fail open; deny rules `Edit(.work-process/decisions.jsonl)`, `Write(...)` [S16; S17]; Bash guard | SOFT as proof; E against Edit and Write; best-effort for Bash (ALIGN: A1, B2, G5) | on |
| Agent never merges | deny rules on merge commands and the host MCP merge tool [S17] | C (other routes exist; F-11) | on |
| Non-author approval | branch protection, read through the host API at setup | E when verified | required for the claim "hard"; else T9 is C |
| Deploy needs a person | ask rule on the deploy command [S17] | E (interactive) | on in Release mode prepare |
| Unattended runs | `--permission-mode dontAsk` or `-p`, so an ask becomes a denial [S17]; `denyInsteadOfPrompting` is user or managed scope, so setup shows the line and never writes it (ALIGN: B10) | E | written for any scheduled run (VAL-FIX: F-16) |
| Locked tests | dev-flow guard hook and speclock CI job [S23 5.1] | E | on (exists) |
| Process files valid | CI step: processcheck.py (ALIGN: G8) | E in CI | on |
| Board brief at session start | SessionStart plugin hook, context only; exits 0 without .claude/process.json [S16] (ALIGN: B3) | none (display) | on |
| Lock against turning hooks off | managed settings only [S16; S17] | E | not offered (admin only) |

## Open questions (owner decision; recommended answer and reason)

1. Start point of cycle time: commitment (this model) or first In progress? Recommended: commitment, because the KU system lead time and the SRM's commitment are the same point [S2]; the commitment is the entry into Next (ALIGN: handover); Azure starts at Active or Committed, so Next maps to it.
2. Status history: the move log (this model) or tracker history? Recommended: move log now, tracker history later per tracker when a source is verified (F-08).
3. CLOSED by ALIGN: handover: the ready approval (handover-ready, P3) and the commitment (T2, P4) are 2 acts in each process, so one answer for both is not offered (../common/handover.md section 6).
4. Personal WIP 2: recommended: warning only until 2 flow reviews give data (no source).
5. Solo review: recommended: T33 with Release mode prepare, so the Go is a second look on another moment (DESIGN; S11 says a second person is better). ALIGN: E: T33 now needs the required check agent-review and the own merge, not a typed `approve`.
6. Ledger proof against cross-session messages and /loop ticks (S16): recommended: sign each decision log line with an HMAC key outside the repo and deny Read of the key path [S17]; the decision log stays SOFT with or without the key (ALIGN: A1).
7. Plugin name and home: one plugin for /flow and the processes, or two. Recommended: two (the processes need /flow, not the other way).
8. CLOSED by ALIGN: D (one rule for all processes): the item keeps its state with the flag `rolled back`, a new linked bug fixes the cause, and a revert sends the item to Removed. The owner question is in `../common/open-questions.md`.

9. Absent person at a stop (TEST-FIX: C19): a deputy for each hat? Recommended: K2 asks one deputy for the SRM, the reviewer, the release approver, and the incident owner; movecheck accepts the git user of the deputy; the brief names each item that waits for a person for more than 1 work day. No source gives a deputy rule; today an absent SRM stops all commitment.
10. A second incident while one expedite item is on the board (TEST-FIX: C20): wait, or replace? Recommended: the incident owner may expedite the second one only with a typed `expedite <key>` that names the first one, and E4 reviews each such case; the limit of 1 stays the default (DESIGN [S13]).
11. Cycle time after T31 (reopen) and a new commit (TEST-FIX: SC18): from the first or the last commitment? Recommended: the first, because the customer waits from the first commitment [S2 commitment point]; flowmetrics.py counts the reopen days in blocked time. Default applied: the first commitment; reopen days count as blocked time (2.2, 2.4).
12. Unattended runs (TEST-FIX: C21): dev-flow:build lets an answer sheet approve the plan gate ("With an answer sheet, the sheet approves the plan gate and the lock", build references/spec.md:80). Does that count as H4 in this process? Recommended: yes only when the member committed the sheet for that item key before the run (git author = member); the run never pulls (T6) and never opens a pull request (T7) without a typed line. Default applied: the sheet counts only when the member committed it for that key before the run; no pull and no pull request without a typed line (2.5 H4).
13. Bug found during the work (TEST-FIX: SC3): where does the draft wait until the SRM approves the push? Recommended: the member drafts it with product-flow:bug-item, the draft waits in the flow file of the found-in item under "## Found", and the next replenishment pack shows it for the push approval (backlog-push "Never create items without the approval of a human"). Default applied: the draft waits in the flow file of the found-in item under "## Found"; the next replenishment pack shows it (rule 8, E1).

## Sources

- S1 Coleman, Vacanti, The Kanban Guide v2025.5, 2025-05-01, https://kanbanguides.org/the-kanban-guide/
- S2 Kanban University, The Official Guide to the Kanban Method v2.1, 2026-11, PDF https://kanban.university/wp-content/uploads/2026/11/The-Official-Guide-to-the-Kanban-Method-English-v2.1-11.26.pdf (cadence table p.14); page https://kanban.university/kanban-guide/
- S3 Anderson, Carmichael, Essential Kanban Condensed, 2016, copy https://www.thescrummaster.co.uk/wp-content/uploads/2019/09/Essential-Kanban-Condensed-v1.0.0.pdf (official file at leankanban.com/guide)
- S4 Scrum.org, Kanban Guide for Scrum Teams, 2021, https://www.scrum.org/resources/online-kanban-guide-scrum-teams
- S5 Atlassian Support, configure columns and statuses, https://support.atlassian.com/jira-software-cloud/docs/configure-columns/
- S6 Microsoft Learn, Azure Boards: state categories https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories ; cycle time https://learn.microsoft.com/en-us/azure/devops/report/dashboards/cycle-time-and-lead-time ; board https://learn.microsoft.com/en-us/azure/devops/boards/boards/kanban-overview (2026-11-03)
- S7 GitHub Docs, board layout and built-in automations, https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout
- S8 GitLab Docs, work item status and issue boards, https://docs.gitlab.com/user/work_items/status/
- S9 Linear Docs, triage and issue properties, https://linear.app/docs/triage
- S10 DORA, WIP limits and visual management, https://dora.dev/capabilities/wip-limits/
- S11 DORA, streamlining change approval, 2025-10-30, https://dora.dev/capabilities/streamlining-change-approval/
- S12 DORA, working in small batches, 2025-12-08, https://dora.dev/capabilities/working-in-small-batches/
- S13 Vacanti, Little's Law: It's Always The Assumptions, 2023-05-23, https://55degrees.se/post/littles-law-assumptions
- S15 Anthropic, Measuring agent autonomy, 2026-02-18, https://www.anthropic.com/research/measuring-agent-autonomy (context only; not support for a rule)
- S16 Claude Code Docs, hooks reference, read 2026-12-19, https://code.claude.com/docs/en/hooks.md
- S17 Claude Code Docs, permissions and permission modes, read 2026-12-19, https://code.claude.com/docs/en/permissions.md
- S18 GitHub Docs, about Copilot coding agent, https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent (context only)
- S19 METR, update 2026-02-24, https://metr.org/blog/2026-02-24-uplift-update/
- S20 DORA 2025 report announcement, 2025-09-23, https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report
- S22 Internal: round 2 plan for /flow, plan-final-v2.md and plan-v3-grill.md, 2026-12-19
- S23 Internal: plugin fit report, processes/_fit/plugin-fit.md, 2026-12-19
- GIT Internal: git rules of round 3: owner decisions D4-D8, ../common/decisions-round3.md; git research round 2 with sources S1-S41 and quotes, ../git/git-research-2.md; git rules R1-R7, ../git/git-flows.md; 2026-12-20 (section 2.7 and git.md)
- Removed: S14 (no URL) and S21 (opinion, no URL); their rules are now DESIGN. VAL-FIX: F-17.
