# AI-assisted Scrum (process id `scrum-ai`)

Date: 2026-12-19. Status: design, revised after validation (`validation.md`). Machine model: `process.json` in this folder (layers 2 and 3, plus `human_stops`; `processcheck.py`: 0 errors).
Citation rule: each rule has a source id `[Sn]` (list at the end) or `DESIGN: <reason>`. Fixes after validation carry `VAL-FIX: F-xx`. Fixes after the walk-through test carry `TEST-FIX: <case id>` (`test-report.md`). `ALIGN: <rule>` marks a change that follows `../common/common.md` (rules A-L). Term changes in the whole file (ALIGN: G7, G8, G9): the old skill "board check" is `work-process:board`; the old skills for Sprint Planning, Sprint Review, and the Retrospective are `work-process:cycle` (modes plan, review, retro); the old WIP script is `movecheck.py --wip`; the "recorder" is `decisionlog.py`; the item type "incident" is "hotfix"; Files mode uses a `**Board:**` line. An item that the autonomous process hands over (ALIGN: handover, K3): a ready item that is not eligible (autonomous T2b) enters Ready for development with no new P3, and a request that autonomous T2 hands over at intake starts in Backlog with its records; P1 and P3 are not asked again when the requester is the PO or the delegate and the spec is unchanged (ALIGN: K4). The process is Scrum Guide 2020 [S1] plus the Kanban practices for Scrum teams [S2][S3]. No later official Scrum Guide was found.

## Layer 0: the shared front (ALIGN: handover, 2026-12-19)

This process uses the backlog process and the hand-over of the 5 work processes unchanged. The reference is ../common/backlog-process.md (request to ready), ../common/handover.md (the one transition "Ready for development", id handover-ready), and ../common/roles.md (the role catalogue). For Backlog, Refining, Ready, and the transitions B1-B7 and handover-ready, those files and this layer replace the older text of the layers below. The own part of this process starts at the pull.

What changed in this process:
- Intake and Backlog are one state, Backlog. The accept of the PO (P1) is the trigger of B1, not a move of its own.
- The small-item door T4b is gone: a small item takes B1 and handover-ready in one sitting, with one push into Ready.
- The "Size:" line of a Developer stays a condition of Sprint Planning (T8, T8b), not of the hand-over.
- T18 (Sprint Backlog -> Ready) is the reverse of the pull: no new approval.

### 0.1 The shared states and transitions (the same in each process)

| State (id) | Limit in this process |
|---|---|
| Backlog (backlog) | none |
| Refining (refining) | 5 |
| Ready for development (ready) | none on entry |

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
| T1 | P1 is now the trigger of B1 |
| T2 | B3 |
| T3 | B1 |
| T4 | handover-ready |
| T4b | B1 + handover-ready |
| T5 | B2 |
| T6 | B4 |
| T7 | B3 |

### 0.3 The pull, the way back, and the expedite exception (own transitions)

- The pull: E1 Sprint Planning; T8b during the Sprint. Who: the Developers select, with the PO. Commitment point: first In Progress. Human stop: P4 batched. Each pull runs readycheck.py again.
- The way back (../common/handover.md section 4): T15, each to Refining, also over its limit; the way into Ready is handover-ready again.
- The expedite exception (../common/handover.md section 5): T19, from Backlog, by the incident owner.

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| T8 | Ready for development -> Sprint Backlog (To do) | Sprint Planning: Developers select the item for the Sprint Goal | dev | Sprint Goal recorded in the sprint record; Developers' selection recorded, with a How line per item or 'plan at pull' (VAL-FIX: F-06); previous sprint record has Review and Retro sections (VAL-FIX: F-16); readycheck.py exit 0 again (the item can be days old) [ALIGN: handover] | sprintcheck.py: the sprint record has a Goal line and lists the item; the previous record has Review and Retro sections; readycheck.py passed; the item has a Developer Size: line (TEST-FIX: SC2) |
| T8b | Ready for development -> Sprint Backlog (To do) | During the Sprint: Developers add an item (a bug found during the work, or work for the Sprint Goal); scope is renegotiated with the PO | dev | PO informed (line in the sprint record); Sprint Goal not endangered (Developers' judgement); readycheck.py exit 0 again (the item can be days old) [ALIGN: handover] | sprintcheck.py: the added item has a PO informed line and readycheck.py passed; the item has a Developer Size: line (TEST-FIX: SC4) |
| T9 | Sprint Backlog (To do) -> In Progress | A Developer pulls the next item (expedite, fixed date, then Sprint Backlog order); an agent may start it for that Developer | dev | In Progress plus Blocked below the limit, or the one WIP exception of the Sprint (VAL-FIX: F-21); a named Developer is assignee | workguard.py PreToolUse project hook (onFailure block) runs movecheck.py on the listed tracker write tools (ALIGN: B2, B5): the move is a process transition and the WIP count passes; a guard against agent mistakes, not proof of a human decision (VAL-FIX: F-01) |
| T15 | In Progress -> Refining | During the work the item proves too big or the spec is wrong: the Developer returns it to the PO | dev | Developer decision; the plan gate or Grill 2 shows the reason; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | a changed rule needs a new PO approval: specsync.py diff names the changed rules; work-process:move removes spec:ready, because a PreToolUse hook only allows or blocks (TEST-FIX: SC6) |
| T19 | Backlog -> In Progress | Production is harmed now: the release approver (incident owner) accepts the expedite item; it skips Ready and the Sprint Backlog | release_approver | incident link; no other expedite item in process, or the typed 'expedite <key> over <first key>' of the release approver (DEFAULT (owner may change; ALIGN: L3, this replaces the swap of TEST-FIX: C10): one expedite lane, so a second incident waits in Backlog (ALIGN: handover) and the release approver limits the harm by a rollback; a start at once only with `expedite <key> over <first key>`, a WIP breach with a reason that the Retrospective lists (S5 one expedite lane; DESIGN: the incident owner ranks production harm)); PO informed line in the sprint record (VAL-FIX: F-12) | movecheck.py --wip: at most 1 expedite item in process; a second one only with 'expedite <key> over <first key>' (ALIGN: L3; DEFAULT, Q8), and class expedite was set by a T19 move of the release approver; DESIGN departure from S1 PO ordering: production harm is not a scope call |
| T24 | Backlog -> Removed | The release approver decides the request is not an incident (it may come back as a bug) | release_approver | release approver decision with a reason | release approver decision recorded by the UserPromptSubmit hook (SOFT) |

### 0.4 Roles and stops

| Role id of this process | Role of ../common/roles.md |
|---|---|
| po (Product Owner) | product-owner |
| sm (Scrum Master) | flow-lead (Scrum Master) |
| dev (Developer) | software-engineer |
| reviewer (Reviewer) | software-engineer (reviewer hat) |
| designer (Designer) | ux-designer |
| tech_lead (Tech lead) | tech-lead |
| release_approver (Release approver) | release-manager; also sre (incident owner hat) |
| stakeholder (Key stakeholders) | stakeholder (not in the catalogue) |
| agent (AI agent) | agent |
| automation (Automation) | automation (kept by the devops-engineer) |

The stops P1, P2, and P3 are those of ../common/backlog-process.md section 10 and ../common/handover.md section 7. In the stop table of this file: H1 = P1; H2 = P2; H3 = P3; H4 = P3 input (batched daily). The count for one small item does not change: P1 and P3 before the pull.

Check: processcheck.py gives 0 errors and 0 warnings on process.json after this alignment. The files before it are process.md.pre-handover.bak and process.json.pre-handover.bak.

## Layer 1: Outline

**Purpose.** A team of 2 to 9 people delivers a usable Increment each Sprint toward one Sprint Goal [S1]. AI agents prepare, do, and check; a named person makes each decision [S1][S8][S18]. `/flow` does the work on one item (Know, Story, Design, Build, Verify, Release, Learn) [S51]; this process adds the team level: cadence, board, statuses, WIP, events, metrics. It covers items that fit one Sprint; epics and features stay above the board as parents written by `product-flow:epic` and `product-flow:feature` (VAL-FIX: F-04; DESIGN: the board holds what fits a Sprint [S1]).

**Choose it when:** the team wants a fixed cadence with one goal per Sprint and a regular inspection with stakeholders [S1]; one person can be the Product Owner ("one person, not a committee") [S1]; most work can be planned one Sprint ahead; at least 2 people, so that a second person can approve each PR (VAL-FIX: F-10).
**Do not choose it when:** most work arrives unplanned: Kanban has no Sprint [S3]; nobody can be the one PO [S1]; the team wants a person only at intake and before production: choose `autonomous` (owner rule, 2026-12-19); one person only: Kanban is recommended; the solo path of common.md E is allowed with a warning (ALIGN: E7; open question Q1). No source measures the effect of a Scrum event on delivery; the evidence is for small batches, WIP control, test automation, and peer review [S10][S47]. The choice is a fit choice.

**Roles.** Product Owner [S1]; the PO may name a delegate for a period in `## Process` (name, from, to) and stays accountable [S1]; H1, H2, H3, H13, and H15 then accept the word of the delegate, the DECISION comment says `by <delegate> for <PO>`, and only the PO cancels a Sprint [S1] (TEST-FIX: C9). DEFAULT (owner may change): the delegate approves Ready (on Jira the delegate is in the PO group for the dates) and gives H1, H2, H13, H15; the Product Goal and the Sprint cancel stay with the PO (S1: the PO may delegate and stays accountable; only the PO cancels a Sprint) (TEST-FIX: C9). Scrum Master [S1]. Developers [S1]. Reviewer: approves the PR; the server refuses the approval of the PR author and of the last pusher [S40][S44][S45]. Designer and tech lead, when the item has UI work or an architecture signal (VAL-FIX: F-07) [S51]. Release approver (gives `Go:`) [S18][S43]. AI agent: no accountability [S1][S8]; it pushes under the identity of the Developer who started it, so that this Developer cannot also approve (VAL-FIX: F-09; DESIGN).

**Cadence.** Sprint of 1 week (2 to 3 people) or 2 weeks (4 to 9 people) (DESIGN: shorter Sprints give more learning cycles [S1]; agent work is small [S15]). Planning on day 1, Daily Scrum each day, Review and Retrospective on the last day [S1]. Refinement is a continuous activity [S1]. Release on demand, not at the Review [S1].

**Board:** Backlog → Refining → Ready for development → Sprint Backlog → In Progress (⇄ Blocked) → In Review → Done → Released; Removed from Backlog, Refining, or Ready (ALIGN: handover: Intake and Backlog are one state); back to Backlog from In Progress, Blocked, or In Review when the PO stops an item.

```mermaid
flowchart LR
  %% ALIGN: handover: the shared front B1-B7 and handover-ready, then the pull of this process
  B[Backlog] -->|B1 P1 on record, Refining has room| RF[Refining]
  B -->|T19 expedite| P
  RF -->|handover-ready PO: ready key| RD[Ready for development]
  RF -.B2 park.-> B
  RF -.B4 split or remove.-> X([Removed])
  B -.B3 remove / T24 not an incident.-> X
  RD -.B5 rule changed, gap.-> RF
  RD -.B6 park.-> B
  RD -.B7 remove.-> X
  RD -->|T8 Sprint Planning / T8b added in the Sprint| SB[Sprint Backlog]
  SB -.T18 Sprint end, not started.-> RD
  SB -->|T9 pull, WIP check| P[In Progress]
  P <-->|T13 / T14| BL[Blocked]
  P -->|T10 final gate yes| RV[In Review]
  RV -->|T12 changes| P
  RV -->|T11 reviewer approves, merges| D[Done]
  D -->|T16 Go: by release approver| RL([Released])
  D -.T25 rolled back, revert merged.-> X
  P -.T15 too big, spec wrong.-> RF
  P -.T20 PO stops.-> B
```

## Layer 2: Mechanics

### 2.1 Events and activities

Sprint Planning, Daily Scrum, Sprint Review, and Retrospective are Scrum events [S1]. Refinement, Intake triage, Design approval, and Release are activities, not Scrum events, and have no timebox (VAL-FIX: F-15) [S1][S2].

| Name | Cadence | Timebox | Inputs (artifact ids) | Outputs → where | Who decides | Preparation |
|---|---|---|---|---|---|---|
| Sprint Planning | first day of each Sprint | at most 8 hours for a one-month Sprint, shorter for shorter Sprints; DESIGN cap: 1 hour per Sprint week | product_backlog, product_goal, spec_ready, sprint_record, improvement_item | Sprint Goal → sprint record (+ tracker copy where a field exists); forecast from throughput, selected items, Sprint Goal line → repo `docs/sprints/<sprint-id>.md`; sprint field of each selected item → field Sprint / Iteration / Cycle | Scrum Team: Sprint Goal; Developers: selection [S1] | `work-process:cycle (mode plan)` |
| Daily Scrum | each working day, same time | 15 minutes | product_backlog, status, run_file | deviation list: blocked (over 2 working days goes to the SM), aged past the SLE, red CI, failed agent runs, review queue, items that wait for a person at a stop (TEST-FIX: C11) → session message (not stored); BLOCKED and age comments in one batch after one yes → comment BLOCKED; size calls for the refinement window, in the same batch → item line `Size:` | Developers: the plan for the day [S1] | `work-process:board` |
| Refinement (ongoing activity) | continuous; the refinement window is the top N of the order | none: refinement is an activity, not a Scrum event (VAL-FIX: F-15); DESIGN: one question message per item per round, at most 3 rounds | product_backlog, item, flow_file | refined text, spec:ready after the PO's yes → label `spec:ready` + `Approved:` link; questions and answers → comment DECISION; Developer size call in a daily batch → item line `Size:` | PO: text and Ready; Developers: size [S1] | `product-flow:refine` |
| Sprint Review | last day of the Sprint, before the Retrospective | at most 4 hours for a one-month Sprint; DESIGN cap: 30 minutes per Sprint week | sprint_record, sprint_goal, release_record, status | review notes: Sprint Goal met or not, done and released items, feedback → repo `docs/sprints/<sprint-id>.md`; adjusted Product Backlog (new intake items from feedback) → board (backlog order); Product Goal confirmed or changed by the PO → repo `docs/product/goal.md` | PO: backlog changes and Product Goal [S1] | `work-process:cycle (mode review)` |
| Sprint Retrospective | after the Sprint Review, ends the Sprint | at most 3 hours for a one-month Sprint; DESIGN cap: 45 minutes per Sprint week | sprint_record, run_file, review_file, dod, process_config | 1 to 3 improvement actions as chore items → new chore item, label `retro`; retro section with actions and owners → repo `docs/sprints/<sprint-id>.md`; process change via PR, with a decision record → repo `docs/decisions/<nnnn>-<title>.md`; changed process values (WIP, DoD, SLE) → repo `.claude/process.json` + ## Process; Definition of Done change (PR to ## Process) → repo `.claude/rules/delivery.md` (## Process) | Scrum Team: actions [S1]; SM merges the process PR (DESIGN, VAL-FIX: F-16) | `work-process:cycle (mode retro)` |
| Intake triage (activity, not a Scrum event) | when a request arrives; at least each working day | none (VAL-FIX: F-15) | product_goal, product_backlog | flow file with request, route, grill decisions → repo `docs/flow/<slug>.md`; accept or decline decision → comment DECISION; typed decision text (SOFT audit record) → `.work-process/decisions.jsonl` (git-ignored) | PO: accept or decline [S1] | `delivery-flow:flow` |
| Release (activity, not a Scrum event) | on demand, any day; not tied to the Sprint Review | none (VAL-FIX: F-15) | status, release_note, pull_request | release record with Go: and post-deploy result → repo `docs/releases/<version-or-date>.md` | Release approver: Go: [S18][S43] | `delivery-flow:prepare-release` |
| Design approval (activity inside In Progress, before Build; only for UI work or an architecture signal) | per item, when the route needs it | none; at most 2 change rounds | item, flow_file, run_file | Approved: <designer> (designer, <date>) (form of ux-design SKILL.md:34; TEST-FIX: SC1) → repo `docs/work/<item>/ux-design.md`; Accepted: <tech lead> (<date>) → repo `docs/work/<item>/arch.md` | Designer: UX; tech lead: design [S51] | `ux-design:ux-design` |

Timeboxes are from [S1] for a one-month Sprint; the Guide says "shorter for shorter Sprints", so caps per Sprint week are DESIGN. Agent preparation:
- Sprint Planning: a forecast from throughput, not velocity [S2][S37]; the candidates in PO order with class, the Developers' size call, and a one-line How (from Know) or "plan at pull"; a Sprint Goal draft [S53]. Agent work is planned only up to the review capacity of the people (DESIGN after [S9][S13]). The detailed plan of an item is made at the pull (Grill 2, plan gate), because it needs the code of that day and items are small (DESIGN, VAL-FIX: F-06; S1 asks for a plan for the first days only).
- Daily Scrum: deviations, not status: blocked (over 2 working days goes to the SM), items older than the SLE, red CI, failed agent runs, the review queue [S2][S9]; plus the size calls for the refinement window. People decide the plan for the day [S1]. Comments are posted in one batch after one yes (VAL-FIX: F-22). The list is not stored; blocked time and age come from the status history (VAL-FIX: F-14).
- Sprint Review: a working session, not a presentation and not a release gate [S1]. The agent drafts; a person presents (DESIGN [S8]).
- Retrospective: cycle time, review wait, rework rounds, escaped bugs, blocked time [S1][S9]; and who did work by hand this Sprint (DESIGN after [S49][S48]).
- `sprintcheck.py` refuses a new sprint record while the previous one has no Review and Retro section (VAL-FIX: F-16; DESIGN: the SM is accountable that the events take place [S1]).

### 2.2 States

| State | Category | WIP limit (team of 3) | Entry policy | Exit policy | Owner |
|---|---|---|---|---|---|
| Backlog | backlog | none | A new request: a flow file with "**Board:** backlog", or a tracker item that a person made (spec:draft) [ALIGN: handover]; A parked item (B2, B6), or an item that a rule of the process sends back; It is an option: no commitment, and the PO can remove it at no cost [BP2] | B1 to Refining: P1 on record, Refining below its limit, Ready below its maximum; B3 to Removed: only the PO, with a reason; A hotfix leaves by the expedite transition of the process (handover.md section 5) | PO |
| Refining | backlog | 5 | B1 from Backlog; B5 from Ready; the way back from development (handover.md section 4), also over the limit [ALIGN: handover]; The flow file has the route line and the Grill 1 answers or the skip line | handover-ready to Ready: the contract of handover.md section 2 (readycheck.py exit 0) and the "ready <key>" of the PO; B2 to Backlog (park, or 3 refine rounds with open questions); B4 to Removed (split or remove); A feature or an epic leaves by the parent transition of the process | PO |
| Ready for development | ready | none on entry | The first time only by the transition handover-ready [ALIGN: handover]; Back from the pull state of the process when nobody started the item (the reverse of the pull, for example the end of a Sprint): no new approval, and readycheck.py runs again at the next pull; The contract of handover.md section 2 is true; nobody started; the process has not pulled the item yet | The pull of the process (handover.md section 6); readycheck.py runs again at the pull; B5 to Refining (a rule changes, a gap, or a stale record); B6 to Backlog (park); B7 to Removed | PO |
| Sprint Backlog (To do) | ready | - | The item is in the Sprint record with the Sprint Goal; Iteration or sprint field = current Sprint | A Developer pulled it below the WIP limit, or the Sprint ended or was cancelled | Developer |
| In Progress | in_progress | 3 | A named Developer is assignee; an agent marker shows when an agent works on it; In Progress plus Blocked is below the limit (expedite and the one Sprint exception excepted) | The final gate passed and the Developer said yes to open the PR; or the item is blocked; or it goes back to Refining; Sprint end: carried over to the next Sprint with the Developers' and the PO's line in the sprint record, or returned by T15 or T20 (VAL-FIX: F-03) | Developer |
| Blocked | in_progress | - | A blocker comment names what it waits for, the owner of the blocker, and the date; Counts against the In Progress limit | The blocker is removed and the comment updated; Blocked over 2 working days: work-process:board names it to the SM (DESIGN after S5 blocker policy) | Developer |
| In Review | review | 3 | A PR exists and is linked to the item; workcheck --final and speclock check gave 0 errors; review.md has 0 open blocking findings | A reviewer who did not start the agent run approved, required checks are green, a person merged; or the review asks for changes | Reviewer |
| Done | done | - | The PR is merged and each Definition of Done check is green; The results comment is on the item | The release approver gave Go: and the post-deploy check is green; or there is nothing to deploy; Failed post-deploy check (ALIGN: D1-D6): a person or the pipeline rolls back; the item stays Done with the label `rolled-back`; a new linked bug item (`source: <key>`; a hotfix when production is still harmed) fixes the cause; the next Go covers both; with `rollback <key> revert` the revert PR merges and the item goes to Removed (T25) (VAL-FIX: F-03) | Developer |
| Released | done | - | The release record has Go: <name> (<date>) and a green post-deploy check, or the flow file says nothing to deploy | None: a later problem is a new bug item with a source link | Release approver |
| Removed | removed | - | The PO declined, removed, or split the item; the close reason is in a comment | None: a new request starts in Backlog (ALIGN: handover) | Product Owner |

Policies per state are required by the Kanban practice [S2][S3]. ALIGN: handover: "Ready for development" is the hand-over of ../common/handover.md: a small contract (H1-H8) that readycheck.py checks, with no estimate and no Sprint. The Guide's "ready for selection" [S1] is the selection at Sprint Planning (T8): there the Developers who do the work size it [S1] (VAL-FIX: F-06), and readycheck.py runs again. The ready check differs per item type (VAL-FIX: F-05): story and bug = Behaviour spec checks [S53]; chore = a `## Checks` table with at least one check, as dev-flow:build asks for a chore [S53]; spike = the question, the time box, and the decision it feeds [S51]; hotfix = the bug checks on the hotfix form (one broken rule, `specsync.py --kind bug`), run at T10 because an incident skips Ready (TEST-FIX: SC8).

### 2.3 WIP rules

1. WIP = items in In Progress, Blocked, and In Review [S3]. The team controls it explicitly [S3] and sticks to the limit [S2].
2. In Progress + Blocked ≤ number of Developers (DESIGN default; no source gives an optimal limit, so inspect it at each Retrospective [S3]). A blocked item counts, so a block gets attention (DESIGN: "stop starting, start finishing" [S4]).
3. In Review ≤ number of reviewers (DESIGN after [S9]: limit agent throughput to human review capacity; PR review time rose 91% in high-AI teams [S13]).
4. Refining ≤ 5 (DESIGN: caps the question load on the one PO).
5. An agent run is not a WIP item: it works on an item that a Developer pulled (DESIGN: a person keeps the accountability [S1]).
6. Exception: at most one per Sprint, written by the SM as `WIP exception: <name>, <reason>, <date>` and listed at the Retrospective (VAL-FIX: F-21; DESIGN: S2 asks to stick to the limit, so the exception is rare and visible). Expedite may pass the limit (2.4).
7. Tracker WIP limits are warnings only [S22][S27][S32][S34]; the check is `movecheck.py --wip` in the move guard (3.4).
8. A limit applies to a new start: B1 (Refining), T9 (In Progress), T19 (expedite count). A return inside the work (T12, T14, T15) is never refused by a limit; T15 enters Refining also over its limit, and no new B1 starts until Refining is under it (ALIGN: handover); the daily list shows a column that is over its limit (TEST-FIX: SC6, SC7; DESIGN: "stop starting, start finishing" [S4]).

### 2.4 Classes of service and pull order

| Class | Use | Policy |
|---|---|---|
| Expedite | production harmed now (incident; A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item (D12). Intake: a user report, taken in by the service desk or another person.) | the release approver (incident owner) accepts or declines (T19, T24); the PO is informed in the sprint record; at most 1 at a time; DEFAULT (owner may change; ALIGN: L3, this replaces the swap of TEST-FIX: C10): one expedite lane, so a second incident waits in Backlog and the release approver limits the harm by a rollback; the release approver can start it at once only with `expedite <key> over <first key>`, a WIP breach with a reason that the Retrospective lists (S5 one expedite lane; DESIGN: the incident owner ranks production harm); may pass the WIP limit; skips Ready and the Sprint Backlog [S4][S5][S51]. DESIGN: a departure from PO ordering [S1], because production harm is not a scope call; the merge and `Go:` stay HARD (VAL-FIX: F-12) |
| Fixed date | a real external date | PO sets the due date and orders it [S4] |
| Standard | all other items | PO order [S1][S4] |
| Intangible | chores, upgrades, retro actions | at least 1 per Sprint (DESIGN: improvement needs room [S1]) [S4] |

Pull order in the Sprint: expedite, fixed date due in this Sprint, then the Sprint Backlog order (DESIGN). One expedite lane only [S5]. Item size: fits one Sprint [S1]; target: the SLE (DESIGN: small batches [S10]; agent success falls as task length grows [S15]).

### 2.5 Definition of Done (default; the team may add items [S1])

1. Ready check of the type passed; story, bug, and hotfix (hotfix form, TEST-FIX: SC8): each rule has a locked test that passes (`speclock.py check`) [S53].
2. Build, full test suite, and lint green as required CI checks [S10][S40].
3. `review.md` with 0 open blocking findings; security review when `riskcheck.py` raises it [S53].
4. `docscheck.py` 0 findings; a release note entry [S51][S53].
5. The PR is approved by a person who is not the author or the last pusher [S40][S44][S45] (VAL-FIX: F-09); AI-made work is marked (agent marker, PR label) and reviewed by a person [S8].
Work that misses the Definition of Done is not released [S1].

### 2.6 Proof of a human decision (VAL-FIX: F-01)

The agent never writes `Approved:` or `Go:` by itself. It copies a line from a record that the agent cannot make, with the link. The checked sources:

| Source | Verdict | Why (source) |
|---|---|---|
| (a) UserPromptSubmit hook records the typed text | **SOFT** | The harness, not the model, gives `prompt` [S19]. But the hook also fires on `/loop` ticks, background subagent reports, and messages from other sessions, and the documented input has no origin field [S19]; the record file is within reach of the agent's Bash. Use: audit log `.work-process/decisions.jsonl` |
| (b) PR approval by a user other than the author or last pusher | **HARD** | Server rule: required approvals and "Require approval of the most recent reviewable push" [S40][S41]; GitLab prevents creator approval [S44]; Azure DevOps branch policies [S45]. Holds only when the agent pushes under the starting Developer's identity and has no merge right (deny rules block in every mode [S20]) |
| (c) Tracker transition or comment by the person's account | **HARD on Jira** with a transition condition (Permission, Only Assignee, or Separation of Duties) [S23] when the person makes the move; **SOFT elsewhere**, unless agents use a separate bot account and actorcheck.py reads the actor (ALIGN: A3) | The sources read do not show that GitHub, GitLab, Linear, or Azure DevOps can restrict a manual move [S30][S39][S28], or that a script can read the actor from the history. The agent never holds the PO's token (DESIGN) |
| (d) AskUserQuestion answer | **SOFT** | A PreToolUse hook can fill `answers` through `updatedInput` [S19]; with `askUserQuestionTimeout` set, an open question closes and Claude proceeds on its own judgment [S55]; a subagent cannot ask [S56] |
| Environment approval for production (`Go:`) | **HARD** | Required reviewers on the environment [S43]; GitLab deployment approvals [S44]; Azure DevOps approvals and checks [S45] |

The move token of 3.4 guards against agent mistakes; it is not proof of a human decision (VAL-FIX: F-01). ALIGN: A: rows (a) to (d) are the sources A1 to A4 of common.md; the environment approval is part of A2.

### 2.7 Human stops (VAL-FIX: F-02, F-11)

| Stop | Step | Person | Sees (evidence package) | Decides | Proof | Applies |
|---|---|---|---|---|---|---|
| H1 (P1) | B1, B3, E6 (ALIGN: handover) | Product Owner | route line; request summary (at most 10 lines); duplicate hits; Grill 1 round 1 (at most 5 questions, each with a recommended answer) | `ok` (accept) \| answers \| `skip` \| `route` \| `remove <reason>` (decline) | typed text in the main session, recorded by a UserPromptSubmit hook: **SOFT [S19]** | every item except hotfix |
| H2 (P2) | E6 | Product Owner | Grill 1 round 2: only the gaps that Know could not settle (at most 5 questions with recommended answers) | answers \| ok | typed text, UserPromptSubmit record: **SOFT [S19]** | feature-size requests, or when a gap exists |
| H3 (P3) | handover-ready (ALIGN: handover; for a small item in the same sitting as H1) | Product Owner | in a message of its own: the exact item text or the changes; the readycheck.py result; the signals (UI work, architecture); the push summary of a new item | `ready <key>` (or the PO's own Ready move in the tracker) \| `change` \| `split` \| `park` \| `remove <key> <reason>` | the strongest source of the project (common.md A7): a tracker transition by the PO's account under a Jira condition for the PO group, or a bot account for agent writes: **HARD on Jira [S23] or with a bot account; SOFT elsewhere** | each story, bug, chore, and spike |
| H4 (P4 input) | E2, E3 | Developer (ALIGN: handover: the `Size:` line is a condition of T8, not of the hand-over) | daily batch: each item of the refinement window with the agent's size proposal (tier, rules, criteria) and fits-one-Sprint yes or no | confirm \| change \| needs split | typed text, UserPromptSubmit record: **SOFT [S19]** | batched, once a day |
| H5 (P4) | E1, T8 | Developer | forecast range; candidates in PO order with class, size, a How line; review capacity; Sprint Goal draft | Sprint Goal text \| `commit <keys>` (selection) | sprint record merged by a PR that another person approves: **HARD [S40][S41]** | once per Sprint |
| H6 (P5) | T9 | Developer | Grill 2 (at most 3 questions, small) and the scenario list; medium and large: plan.md summary with size line and design choices | `ok` \| `change` \| `return` (T15) | typed text, UserPromptSubmit record: **SOFT [S19]** | small, medium, large; not patch |
| H7 (P6) | E8 | Designer | mockups of each state, design spec | `design <key>` (Approved) \| `change` (at most 2 rounds) | typed text; ux-design.md reviewed in the PR (H10): **SOFT [S19]; covered by H10** | UI work only |
| H8 (P7) | E8 | Tech lead | arch.md or threats.md options and the ADR draft | `design <key>` (Accepted) \| `change` | typed text; files reviewed in the PR (H10): **SOFT [S19]; covered by H10** | architecture signal only |
| H9 (P9) | T10 | Developer | final report (at most 250 words): tests n of n, checks, review result, risk, how to undo | `pr <key>` \| `change` \| `return`: back to the PO by T15; only the PO stops the item (T20, H15) (TEST-FIX: SC6) | typed text, UserPromptSubmit record: **SOFT [S19]; followed by H10** | every item, once: after T12 the fix commits go to the open PR without a new H9 (TEST-FIX: SC7) |
| H10 (P10) | T11, T12, T22 | Reviewer | PR diff; Testing, Risk, How to undo; CI results; review.md | approve \| request changes \| close | PR approval by a user who is not the author or the last pusher, enforced by the server: **HARD [S40][S41][S44][S45]** | every item |
| H11 (P11) | T16, E7 | Release approver | release record: scope with item keys, notes, flags, rollback steps, post-deploy check | `go` \| `no-go` \| `rollback <key> [revert]` | environment approval by a required reviewer, enforced by the CI server: **HARD [S43][S44][S45]** | once per release |
| H12 (P12) | T19, T24 | Release approver | incident facts, last deploy diff, rollback option | `expedite <key>` (fix forward) \| `rollback` \| `route fix` (not an incident) | typed text, UserPromptSubmit record; the merge (H10) and Go (H11) stay HARD: **SOFT [S19]** | hotfix only |
| H13 (P13) | E4 | Product Owner | summary against the Sprint Goal; released items; metrics | Goal met yes or no \| backlog changes \| Product Goal | sprint record merged by PR: **HARD [S40][S41]** | once per Sprint |
| H14 (P13) | E5 | Scrum Master | data pack: cycle time, review wait, rework rounds, escaped bugs, blocked time | 1 to 3 actions \| process change | process change merged by PR with CODEOWNERS: **HARD [S42]** | once per Sprint |
| H15 (P14) | B2, B3, B6, B7, T20, T21 | Product Owner | item, reason, work done so far | `park` \| `remove <key> <reason>` | typed text, UserPromptSubmit record; work-process:board audits the actor: **SOFT [S19]** | on demand |

If the person does not answer, nothing moves (DESIGN). An agent run without a person (at night, headless, or a subagent, which cannot ask [S56]) stops at the next stop, writes the evidence package of that stop to `run.md`, and `work-process:board` lists the item under `waiting for a person` in the next daily list; a closed or timed-out question is no answer [S55] (TEST-FIX: C11; ALIGN: A8). A build answer sheet counts only for H6, and only when the named Developer committed it for that item key before the run (ALIGN: A9). DEFAULT (owner may change): no PR, also no draft PR, before H9; the agent pushes the branch, so CI runs on the branch at night, and the PR opens after the Developer's yes (DESIGN: safest choice; the final gate H9 stays before the PR [S51]) (TEST-FIX: C11). Counts per item, from this table only (ALIGN: J1-J4: the common ids are in the first column and the words are those of common.md H; P8, the lock approval of a high-risk rule, is as build asks today; P15 Learn is part of H14; batched stops not counted: H4 daily, H5, H13, H14 per Sprint, H11 per release except hotfix):

| Route | Stops per item | HARD among them |
|---|---|---|
| Small story (B1 and handover-ready in one sitting) | H1, H3, H6, H9, H10 = 5 (+H7 with UI work) | H10; H3 on Jira |
| Medium story or feature child | H1, H2 if a gap, H3, H6, H7 if UI, H8 if architecture, H9, H10 = 5 to 8 | H10; H3 on Jira |
| Bug or chore | H1, H3, H6 (not patch), H9, H10 = 4 to 5 | H10; H3 on Jira |
| Spike | H1, H3, H9, H10 = 4 (Grill 2 is off for a spike [S52]) | H10 |
| Hotfix | H12, H9, H10, H11 = 4 | H10, H11 |

For comparison, plugin-fit counts 8 to 9 for a medium story today [S53]. No stop sits on a status move that a check can guard (DESIGN: DORA advises to "replace heavyweight change-approval processes with peer review" [S10]; VAL-FIX: F-18).

### 2.8 Work on one item: `/flow` stages on the board [S51][S52]

Backlog: Intake + Grill 1 round 1 (H1, then B1). Refining: Know, Grill 1 round 2, stage Story. Ready for development: the hand-over (handover-ready, H3; ALIGN: handover). Sprint Backlog: team selection. In Progress: Grill 2, Design (H7, H8), plan gate, Build, the Verify reviews of the build. In Review: PR, CI, human approval. Done: merged; the release note is in the PR branch, RESULTS is posted at the merge (plan revision V1 F2 [S51]). Released: stage Release. Learn: Retrospective; each finding is a new request in Backlog with a `source:` link [S51]. The flow file gets the evidence lines `Item status: <state> (<link>, <date>)` and `Results: <link>` from `work-process:move` after each post (VAL-FIX: F-08).

### 2.9 Metrics

| Metric | Definition | Computed by | Source |
|---|---|---|---|
| Work in Progress | The number of items started but not finished: items in In Progress, Blocked, and In Review | script | [S3] |
| Throughput | The number of items that reached Done per Sprint (count, no size) | script | [S3] |
| Cycle Time | Elapsed time from the first move to In Progress to the move to Done | script | [S3] |
| Work Item Age | Elapsed time from the first move to In Progress to now, for items not yet Done | script | [S3] |
| Service Level Expectation | Elapsed time with a probability, for example 85% of items reach Done in 5 days or less; the 85th percentile of at least 20 finished items; before that a labelled best guess (ALIGN: C1-C3) | script | [S3] |
| Sprint forecast | Range of items the team can finish next Sprint: lowest and highest throughput of the last 3 Sprints; a forecast does not replace empiricism | script | [S37] |
| Review wait | Elapsed time an item stays in In Review, per item and as the 85th percentile per Sprint | script | [S13] |
| Blocked time of finished items | Sum of the time in Blocked for each item that reached Done in the Sprint; the start is the `since` date of the BLOCKED comment, not the batched status move (TEST-FIX: SC3) | script | [S5] |
| Sprint Goal met | Yes or no, recorded by the Scrum Team at the Sprint Review (a team record, not a Scrum Guide metric) | person | [S1] |
| Change lead time | Time from commit to version control to deployed in production | script | [S46] |
| Deployment frequency | Number of deployments to production per Sprint | script | [S46] |
| Change fail rate | Share of deployments that require immediate intervention (rollback, hotfix, or fix) (DORA wording; VAL-FIX: F-17) | script | [S46] |
| Failed deployment recovery time | Time from a failed post-deploy check to a green check again (release record times) | script | [S46] |
| Deployment rework rate | Share of deployments that were not planned and were made to fix a problem in production (incident or hotfix releases) | script | [S46] |

Not used: velocity and story points. They are not in the Scrum Guide [S1]; throughput counts items without size [S2]; the move from story points to flow metrics went with a 42% shorter cycle time in one case (weak evidence) [S47]. Perceived speed with AI can differ from measured speed: an early-2025 study [S14], superseded by an update that calls its new data an unreliable signal [S54] (VAL-FIX: F-19). Data source per tracker (VAL-FIX: F-13): the status history through the tracker API where setup confirms the call; else the `## Log` lines that `work-process:move` writes in the flow file; files: the `## History` table (date, from, to, actor) that `work-process:move` writes in the item file (TEST-FIX: C12). A move made by hand in the tracker UI shows up only in the tracker history (DESIGN). The metric "human interventions per agent run" is dropped: no run.md field holds it (VAL-FIX: F-13). Jira counts Canceled in the right-most column as complete [S22], so `flowmetrics.py` counts by status, not by column (VAL-FIX: F-20).

**Git (round 3, 2026-12-20; ALIGN: D10).** The full rule table, with the owner decisions D4-D8 and source GIT, is in [git.md](git.md). In short: one branch `<type>/<key>-<slug>` for each item from an up-to-date main, an own worktree with its own port and test database for each agent or parallel item (D7), squash merge by a person (D4), main merged into an open pull request and never a force push by the agent (D5), and a tag at the Go. A hotfix (T19) is fixed on main by a normal pull request; when Done (merged) holds items without a Go, the fix is then cherry-picked with `-x` onto `release/<production tag>` and released from there (D6). A bug goes through Ready as a bug item and is fixed on `fix/<key>-<slug>` with the test of the broken rule first; a bug found in the work is "in this run" (a commit on the same branch) or a new item (common L2).

## Layer 3: Detail

### 3.1 Transitions

Every move goes through `work-process:move` (DESIGN: CLAUDE.md is guidance, a hook is enforced [S18][S19]). Column "Stop" names the human stop of 2.7.

| Id | From | To | Trigger | Who moves | Writes → where | Hard check (mechanism) | Stop | Source |
|---|---|---|---|---|---|---|---|---|
| B1 | Backlog | Refining | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it (ALIGN: handover) | PO; the agent may do the move | state Refining; route line, Grill 1 answers or "grill-goal: skipped by <name> (<date>)" | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum | P1 | ../common/backlog-process.md section 7 |
| B2 | Refining | Backlog | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions (ALIGN: handover) | PO; the agent may do the move | state Backlog; reason and the open questions | none | P1 or P3 option park | ../common/backlog-process.md section 7 |
| B3 | Backlog | Removed | The PO declines or removes the item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) | P1 option remove; P14 | ../common/backlog-process.md section 7 |
| B4 | Refining | Removed | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed (resolution split, or the reason); reason and the child keys | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO | P3 option split or remove | ../common/backlog-process.md section 7 |
| handover-ready | Refining | Ready for development | The PO answers "ready <key>" to the question "Is this item ready to build?" (ALIGN: handover) | PO; the agent may do the move | spec:ready (by the refine pass); the item, created by backlog-push when it is new; "Approved: <name> (<role>, <date>, <proof reference>)" and the comment "Ready for development" with the spec fingerprint, the signals, and the links; state Ready; decision "ready <key>" with its proof reference. Requires: the contract H1-H8 of ../common/handover.md section 2 | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process | P3 | ../common/backlog-process.md section 7 |
| B5 | Ready for development | Refining | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process (ALIGN: handover) | PO; the agent may do the move | state Refining; spec:draft when a rule changes; reason | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit | - | ../common/backlog-process.md section 7 |
| B6 | Ready for development | Backlog | The PO parks a ready item ("park <key>") (ALIGN: handover) | PO; the agent may do the move | state Backlog; spec:draft; reason | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready | P14 | ../common/backlog-process.md section 7 |
| B7 | Ready for development | Removed | The PO removes a ready item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) | P14 | ../common/backlog-process.md section 7 |
| T8 | Ready for development | Sprint Backlog (To do) (ALIGN: handover: the pull) | Sprint Planning: Developers select the item for the Sprint Goal | Developer; agent yes: after the selection is in the sprint record | item listed under Selected → repo `docs/sprints/<sprint-id>.md`; sprint or iteration field = current Sprint → field Sprint / Iteration / Cycle; status Sprint To do → field Status (+ history) | sprintcheck.py: the sprint record has a Goal line and lists the item; the previous record has Review and Retro sections; readycheck.py passed; the item has a Developer `Size:` line (TEST-FIX: SC2) (**script**) | H5 | [S1] |
| T8b | Ready for development | Sprint Backlog (To do) (ALIGN: handover: the pull) | During the Sprint: Developers add an item (a bug found during the work, or work for the Sprint Goal); scope is renegotiated with the PO | Developer; agent yes: after the `PO informed` line | item listed under Added during the Sprint, with PO informed: <date> → repo `docs/sprints/<sprint-id>.md`; sprint field = current Sprint → field Sprint / Iteration / Cycle | sprintcheck.py: the added item has a PO informed line, readycheck.py passed, and the item has a Developer `Size:` line (TEST-FIX: SC4) (**script**) | - | [S1] |
| T9 | Sprint Backlog (To do) | In Progress (ALIGN: handover: the pull) | A Developer pulls the next item (expedite, fixed date, then Sprint Backlog order); an agent may start it for that Developer | Developer; agent yes: for the named Developer, below the WIP limit | assignee = Developer; agent marker (Linear Delegate or label agent:claude) only when an agent runs (VAL-FIX: F-22); files: an `**Agent:** claude` line (TEST-FIX: C12) → tracker item fields; status In Progress → field Status (+ history); run.md header created → repo `docs/work/<item>/run.md` | workguard.py PreToolUse project hook (onFailure block) runs movecheck.py on the listed tracker write tools (ALIGN: B2, B5): the move is a process transition and the WIP count passes; a guard against agent mistakes, not proof of a human decision (VAL-FIX: F-01) (**hook**) | H6 | [S2][S3][S19] |
| T10 | In Progress | In Review | Final gate: the Developer reads the report and says yes to open the PR; after T12 the item returns by T10 when the fix commits are on the open PR and the checks pass, without a new H9 (TEST-FIX: SC7) | Developer; agent yes: opens the PR after the Developer's yes | PR opened and linked in the development field → PR, in the item's development field; status In Review → field Status (+ history); review result with 0 open blocking findings → repo `docs/work/<item>/review.md` | per type: story and bug = workcheck.py --final + speclock.py check; chore = ## Checks table results; spike = fresh reviewer checked the answer; hotfix = the bug checks on the hotfix form (TEST-FIX: SC8); review.md 0 open blocking findings (VAL-FIX: F-05) (**script**) | H9 | [S51][S53] |
| T11 | In Review | Done | A reviewer approves; the PR author and the last pusher cannot count as approvers; required checks are green; a person merges; the tracker automation sets Done, or, where no automation exists (files, or a tracker without a PR integration), `work-process:move` copies the merged state that it reads from the git host (TEST-FIX: SC1, C12) | Reviewer; agent no | status Done (tracker automation on PR merged, else a copy of the merged state by work-process:move) → field Status (+ history); what changed, PR and merge commit, tests, review, release note, undo → comment RESULTS; release note under Unreleased (in the PR branch before the merge) → repo `CHANGELOG.md` (Unreleased) | server rule: Require a pull request, required approvals, Require approval of the most recent reviewable push (GitHub); prevent author and committer approval (GitLab); requestors may not approve (Azure DevOps); required status checks; the agent account has no merge right (**person**) | H10 | [S40][S41][S44][S45] |
| T12 | In Review | In Progress | The review asks for changes, CI is red, or a PR comment is blocking | Reviewer; agent yes: when the tool shows changes requested or CI red | status In Progress → field Status (+ history) | round counter of cycle.md: at the cap the agent stops and the Developer decides (**script**) | H10 | [S53] |
| T13 | In Progress | Blocked | The work waits on something outside the team's control now (PO answer, other team, environment, rate limit, failed agent run) | Developer; agent yes: comment in the daily batch | blocker details with the `since` date, posted together with the status move in the daily batch after one yes (posting ask) or at once (posting auto) (VAL-FIX: F-22; TEST-FIX: SC3) → comment BLOCKED; status Blocked → field Status (+ history) | none (DESIGN: no decision to protect) | - | [S5] |
| T14 | Blocked | In Progress | The blocker is removed (answer posted, environment back) | Developer; agent yes: when the tool shows the blocker is gone | blocker removed: date → comment BLOCKED; status In Progress → field Status (+ history) | none (DESIGN: no decision to protect) | - | [S3] |
| T15 | In Progress | Refining (ALIGN: handover: way back, ../common/handover.md section 4) | During the work the item proves too big or the spec is wrong: the Developer returns it to the PO | Developer; agent yes: after the Developer's decision | reason and the open questions → comment DECISION; status Refining; sprint field cleared → field Status (+ history); item removed from the Sprint Backlog → repo `docs/sprints/<sprint-id>.md` | a changed rule needs a new PO approval: specsync.py diff names the changed rules; `work-process:move` removes spec:ready, because a PreToolUse hook only allows or blocks [S19] (TEST-FIX: SC6) (**script**) | - | [S1][S53] |
| T16 | Done | Released | The release approver gives Go:; the pipeline deploys; the post-deploy check is green | Release approver; agent no | Go: <name> (<date>), scope, post-deploy result → repo `docs/releases/<version-or-date>.md`; status Released, a copy by work-process:move of the Go: record and the green post-deploy job (TEST-FIX: SC1) → field Status (+ history); released in <version> → comment RESULTS | environment protection: required reviewer = release approver (GitHub environment, Azure DevOps approval check, GitLab deployment approval); post-deploy check job (**ci**) | H11 | [S18][S43][S51] |
| T17 | Done | Released | Nothing to deploy (spike decision merged, docs or build-only change): the merge is the release | Automation; agent no | status Released → field Status (+ history); Release stage line - with reason → repo `docs/flow/<slug>.md` | flowstate.py check --final: each stage has a line; the Release line names the reason (**script**) | - | [S51] |
| T18 | Sprint Backlog (To do) | Ready | Sprint end (not started items go back) or Sprint cancel by the PO | Developer; agent yes: after the Sprint Review or the PO's cancel | item listed under Returned → repo `docs/sprints/<sprint-id>.md`; sprint field cleared; status Ready → field Sprint / Iteration / Cycle | none (DESIGN: no decision to protect) | - | [S1][S24] |
| T19 | Backlog | In Progress (ALIGN: handover: the expedite exception) | Production is harmed now: the release approver (incident owner) accepts the expedite item; it skips Ready and the Sprint Backlog | Release approver; agent no | item created with class of service expedite; assignee = the Developer whom the release approver names; agent marker when an agent runs (TEST-FIX: SC8) → tracker item fields; run.md header → repo `docs/work/<item>/run.md`; incident owner, rollback option → comment DECISION; status In Progress → field Status (+ history); route hotfix → repo `docs/flow/<slug>.md`; expedite added, PO informed: <date> → repo `docs/sprints/<sprint-id>.md` | movecheck.py --wip: at most 1 expedite item in process; a second one only with `expedite <key> over <first key>` (ALIGN: L3; DEFAULT, Q8), and class expedite was set by a T19 move of the release approver; DESIGN departure from S1 PO ordering: production harm is not a scope call (**script**) | H12 | [S4][S5][S51] DESIGN: departs from S1 ordering |
| T20 | In Progress | Backlog | The PO stops a started item, or cancels the Sprint (VAL-FIX: F-03); the work folder and branch stay | Product Owner; agent yes: after the PO's words | reason, link to the work folder → comment DECISION; status Backlog; sprint field cleared → field Status (+ history); item listed under Returned → repo `docs/sprints/<sprint-id>.md` | PO decision recorded by the UserPromptSubmit hook (SOFT); only the PO cancels a Sprint (**person**) | H15 | [S1] |
| T21 | Blocked | Backlog | The PO stops a blocked item (the blocker will not go away in this Sprint) | Product Owner; agent yes: after the PO's words | reason → comment DECISION; status Backlog; sprint field cleared → field Status (+ history) | PO decision recorded by the UserPromptSubmit hook (SOFT) (**person**) | H15 | [S1] DESIGN |
| T22 | In Review | Backlog | The PR is closed without a merge (PO stops the item, or the approach is rejected) | Product Owner; agent yes: when the PR is closed and the PO decided | reason, PR link → comment DECISION; status Backlog → field Status (+ history) | the PR state closed-not-merged is read from the git host (**script**) | H10 | DESIGN: a closed PR ends the attempt |
| T24 | Backlog | Removed (ALIGN: handover: new states) | The release approver decides the request is not an incident (it may come back as a bug) | Release approver; agent no | reason; link to the new bug request if any → comment DECISION; status Removed → field Status (+ history) | release approver decision recorded by the UserPromptSubmit hook (SOFT) (**person**) | H12 | DESIGN: one authority for incidents |
| T25 | Done | Removed | After a rollback the release approver chooses the revert (`rollback <key> revert`), and the revert PR is merged with its own review (ALIGN: D4b) | Release approver; agent yes: after the revert PR is merged | resolution rolled back, link to the new bug item → comment DECISION; status Removed → field Status (+ history); rollback and revert → repo `docs/releases/<version-or-date>.md` | the merged state of the revert PR is read from the git host (**script**) | H11 | DESIGN: `../common/common.md` D4 |

Sprint end (VAL-FIX: F-03): not started items go back (T18); started items (In Progress, Blocked, and In Review; TEST-FIX: C13) are carried over, with the sprint field set to the next Sprint by `work-process:cycle (mode review)`, and with a line `Carried over: <item>, Developers and PO informed` in the sprint record (DESIGN: Jira also offers a move to a next sprint [S24]), or returned by T15 or T20. Sprint cancel: only the PO [S1]; not started items by T18, started items by T20.

### 3.2 Comment templates (tracker comment; files: a `## Log` line in the item file)

Posting (VAL-FIX: F-08, aligned with the plan [S51]; ALIGN: F1-F4): default "ask"; "auto" covers only status moves with a green check and RESULTS. DECISION is posted with the decision that the person gave in the same turn. START and REVIEW comments are dropped: the agent marker and the PR link carry this (VAL-FIX: F-22).
- DECISION: `Decision: <accept|decline|park|remove|stop|return> by <name> (<date>). Reason: <one line>. Flow: <docs/flow/slug.md>`
- BLOCKED: `Blocked: waiting for <what>; owner of the blocker: <name>; since <date>`; on removal `Unblocked <date>: <what changed>` [S5]
- RESULTS: `Done: <what changed>; PR <link>, merge <sha>; tests <n> of <n>; review <result>; release note <entry>; undo: <revert or flag>`, each number from a command output [S51]
- SPLIT: `Split by <PO name> (<date>) into <key>, <key>; reason: <rule or size>`

### 3.3 Repository files

`docs/flow/<slug>.md` [S51]; `docs/work/<item>/` (`run.md`, `spec.md`, `plan.md`, `review.md`, `ux-design.md`, `arch.md`) [S51][S53]; `docs/sprints/<sprint-id>.md` with 7 sections: Goal, Selected (with How), Added, Carried over or Returned, WIP exception, Review (with metrics), Retro (VAL-FIX: F-22; DESIGN: GitHub iterations have only a name and dates [S31], Azure DevOps has no Sprint Goal field [S53]); `docs/releases/<version-or-date>.md` [S51]; `docs/product/goal.md` [S1]; `docs/decisions/` [S53]; `.claude/process.json`, `.claude/rules/delivery.md` (## Process); `.work-process/` (git-ignored: move token, decision log).

### 3.4 Hard checks: the mechanism (VAL-FIX: F-01)

- **Move guard** (`movecheck.py`, run by the dispatcher `workguard.py`): the one PreToolUse project hook with `onFailure: "block"` [S19] (ALIGN: B2, B3, B5). Matcher: the tracker write tools that setup finds in the session: GitHub `issue_write`, `update_issue_status`, `projects_write`; Azure DevOps `wit_work_item_write`; GitLab `save_work_item` [S53]; Jira and Linear names are found at setup (open question Q5). `work-process:move` runs the hard check of the transition, then writes a one-shot token (`.work-process/move-token.json`: item, from, to, time); the hook allows a status write only with a matching fresh token. Scope: this guards against agent mistakes. An agent with Bash can write the token, so it is not proof of a human decision (2.6). ALIGN: B3, B4: the move guard is a project hook that /setup registers, so with `.claude/process.json` missing or not valid it exits 2 (set up but broken); only the SessionStart plugin hook exits 0 without the file [S19].
- **Other write paths:** deny rules for `gh issue edit`, `gh issue close`, `gh project item-edit`, `glab issue`, `az boards`, `gh pr merge`, and the deploy commands [S20]. Bash patterns can be bypassed by another command form [S20], so `work-process:board` audits each status change against the process transitions and the actor after the fact (DESIGN).
- **Acceptance test of the plugin:** the hook blocks in the modes default, acceptEdits, plan, auto, dontAsk, and bypassPermissions (the sources do not confirm this; test before the claim, open question Q5).
- **WIP** (`movecheck.py --wip`), **Sprint** (`sprintcheck.py`), **Ready** (`readycheck.py`, per item type).
- **Server rules:** 2.6 (b) and the environment approval; CODEOWNERS for `.claude/`, `docs/sprints/`, and the spec lock [S42].

### 3.5 Tracker mapping

| State | Jira | Azure DevOps (Scrum process) | GitHub | GitLab | Linear | Files |
|---|---|---|---|---|---|---|
| Backlog (ALIGN: handover) | Backlog (status category To Do) | New (Basic process: To Do), board column Backlog | Project field Status: Backlog | status Backlog (category To do) | Backlog (type backlog) | **Board:** backlog |
| Refining (ALIGN: handover) | Refining (custom status, category To Do) | New (Basic: To Do) + tag spec:draft, board column Refining | Project field Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| Ready for development (ALIGN: handover) | Ready (custom status, category To Do) | Scrum process: Approved; Agile and Basic process: New (To Do) + tag spec:ready, board column Ready | Project field Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| Sprint Backlog (To do) | To Do + Sprint field = active sprint | Committed + Iteration Path = current sprint + board column To do | issue status Todo + Iteration = @current | status To do + iteration = current | Todo (type unstarted) + cycle = current | **Board:** sprint + **Sprint:** <id> |
| In Progress | In Progress | Committed + board column Doing | issue status In progress | status In progress | In Progress (type started) | **Board:** in-progress |
| Blocked | Blocked (In Progress category) | Committed + tag Blocked + board column Doing | Project Status Blocked (issue open) | status Blocked (In progress category) | Blocked (type started) | **Board:** blocked |
| In Review | In Review (In Progress category) | Committed + board column In Review | issue status In review | status In review (In progress category) | In Review (type started) | **Board:** review |
| Done | Done (right-most column) | Done | issue status Done (closed as completed) | status Done (closes the item) | Done (type completed) | **Board:** done |
| Released | Released (Done category, same right-most column) | Done + tag released | closed as completed + Project Status Released | status Released (Done category) | Released (type completed) | **Board:** released |
| Removed | Canceled (Done category, right-most column) | Removed | closed as Not planned (or Duplicate) | status Won't do (or Duplicate) | Canceled (type canceled) or Duplicate | **Board:** removed |

Notes. Jira: each status is in To Do, In Progress, or Done [S21]; only the right-most column counts as complete [S22]; Sprint membership is the Sprint field; at Sprint close unfinished items go to the backlog or a sprint [S24]. Azure DevOps: Approved = "defined enough ... for sprint planning", Committed = "the team agrees to deliver the item in the sprint" [S26]; Released is a tag, so the default Scrum process states stay (DESIGN, VAL-FIX: F-20); board columns split Committed. GitHub: issue statuses Backlog, Todo, In progress, In review, Done, Not planned, Duplicate [S29]; other names are Project Status options; "Pull request merged" sets Done [S30]; the Iteration field has a name and dates only [S31]. GitLab: categories Triage, To do, In progress, Done, Canceled; Done and Canceled close the item [S33]; custom statuses need Premium or Ultimate and the Owner of the top-level group [S33], so on Free the default is scoped labels `process::<state>` (VAL-FIX: F-20); iterations for Sprints [S35]. Linear: types triage, backlog, unstarted, started, completed, canceled, duplicate [S36]; cycles [S37]; triage [S38]; PR merged sets Done [S39]; delegated issues "still appear" in My issues [S17]. Files (ALIGN: G3): the board state is a `**Board:**` line in `docs/backlog/<key>.md`; `**Status:**` keeps spec:draft or spec:ready [S53].

### 3.6 Plugin mapping

| Step | Skill | Status | Note |
|---|---|---|---|
| E6 | `delivery-flow:flow` | new | Planned in plan-final-v2: Intake, route, Grill 1 round 1 in the same message; reads ## Process for the start state Depends on: plan-final-v2 phase 1. |
| B1, handover-ready | `product-flow:backlog-push` | change | Set the board state from tracker_map (Backlog, or Ready for development when the item is made at H3), set class of service, accept the type chore; today it sets only the label spec:draft; for one item the push summary rides in the H3 message (ALIGN: handover) |
| handover-ready | `product-flow:to-backlog` | change | Small route: B1 and handover-ready in one sitting, the push after the PO's "ready <key>"; then call work-process:move (ALIGN: handover) |
| B1-B7, handover-ready | `work-process:move` | new | One skill moves every item: checks the transition in .claude/process.json, runs its hard check (readycheck.py at handover-ready, movecheck.py --wip on Refining at B1), issues the move token, calls the tracker tool, posts the comment template (DECISION, READY); readycheck.py is a new script (VAL-FIX: F-05) Depends on: new plugin work-process (this design). |
| handover-ready | `product-flow:refine` | change | After the PO's "ready <key>", call work-process:move to Ready for development instead of only setting the label |
| E3 | `product-flow:refine` | exists | Refine pass, one question message, approval of the exact text |
| B4 | `product-flow:user-story` | change | Split mode exists; the size test must read the Sprint length and throughput from ## Process; then work-process:move closes the parent with SPLIT; backlogtree.py gets a split check (change, VAL-FIX: F-23) |
| E1 | `work-process:cycle (mode plan)` | new | Forecast from throughput, candidate list in PO order with class of service, Sprint Goal draft (uses product-flow:product-goal), sprint record, moves T8 Depends on: new plugin work-process (this design). |
| T8 | `work-process:cycle (mode plan)` | new | Moves the selected items after the Developers' yes Depends on: new plugin work-process (this design). |
| T8b | `product-flow:bug-item` | exists | Writes the bug item and pushes it after the PO's approval (bug-item SKILL.md:35-36); the question "in this run or a new item?" is asked by `delivery-flow:flow` (plan-final-v2 loop back 7), not by bug-item (TEST-FIX: SC4); then work-process:move T8b |
| T9 | `dev-flow:build` | change | Accept the item from the pull (next item by the pull order when no key is given); set the agent marker; push under the Developer's identity |
| T9 | `dev-team:deliver-story` | exists | Team mode for large items; G1 is the plan gate inside In Progress |
| T10 | `dev-flow:build` | exists | Final gate report, workcheck --final, speclock check (build SKILL.md:52); build ends with `Next: open the pull request` (final-gate.md:11) and opens no PR: the question 'Approve, and open the pull request?' and the PR are steps of `delivery-flow:flow` (new) (TEST-FIX: SC1) |
| T11 | `work-process:move` | new | Reads the merged state from the tool and posts RESULTS; the tracker automation sets Done, else move copies the merged state (TEST-FIX: SC1, C12) Depends on: new plugin work-process (this design). |
| T12 | `dev-flow:review-comments` | exists | Sorts and fixes review comments with the round cap |
| T13, T14 | `work-process:move` | new | BLOCKED template; the blocked state; updates the BLOCKED comment at T14 Depends on: new plugin work-process (this design). |
| T15 | `work-process:move` | new | Return to Refining; removes spec:ready; clears the sprint field Depends on: new plugin work-process (this design). |
| T16 | `delivery-flow:prepare-release` | new | Planned in plan-final-v2 (option B): release record, stop for Go: by the release approver, post-deploy check Depends on: plan-final-v2 phase 4. |
| T17 | `delivery-flow:flow` | new | End check flowstate.py check --final with a Release line '-' Depends on: plan-final-v2 phase 1. |
| T18 | `work-process:cycle (mode review)` | new | Sprint close: returns not started items to Ready after the review Depends on: new plugin work-process (this design). |
| T19 | `product-flow:bug-item` | change | Hotfix form (1 broken rule, incident link); class of service expedite; the release approver accepts |
| E2 | `work-process:board` | new | Daily deviation list: WIP, age against the SLE, blocked, review queue, red CI, failed agent runs Depends on: new plugin work-process (this design). |
| E4 | `work-process:cycle (mode review)` | new | Done and released items against the Sprint Goal, metrics, feedback as intake items Depends on: new plugin work-process (this design). |
| E5 | `work-process:cycle (mode retro)` | new | Data pack, 1 to 3 actions as chore items, process change by PR and ADR Depends on: new plugin work-process (this design). |
| E5 | `dev-docs:doc-adr` | exists | Decision record for a process change |
| E7 | `delivery-flow:prepare-release` | new | Release record and Go: stop Depends on: plan-final-v2 phase 4. |
| E1 | `product-flow:product-goal` | exists | Sprint Goal text with a Check: line |
| E6 | `dev-setup:setup` | change | New question block Work process that starts work-process:process-setup (layer 4) |
| T20, T21, T22, T24 | `work-process:move` | new | PO stop or Sprint cancel, also of a blocked item (keeps the work folder); T22 reads PR closed-not-merged; T24 the release approver declines an incident request; DECISION comment |
| E8 | `ux-design:ux-design` | exists | UX approval: `Approved: <name> (<role>, <date>)` below the Mode line of ux-design.md (ux-design SKILL.md:34) |
| E8 | `delivery-flow:tech-design` | new | Architecture lenses and the `Accepted:` line of the tech lead in arch.md (plan-final-v2 D8); no skill writes arch.md today (TEST-FIX: SC1) |

New plugin `work-process` (DESIGN: a process is a team fact, not a personal route [S53]). Specs:
- **move**: the only path for a status change. Input: item key, target state, reason. Output: tracker status, comment template, token, `## Log` line, the flow-file evidence lines; files tracker: a `## History` row in the item file (TEST-FIX: C12). Checks: the transition exists for the item type and role; its hard check passes; for H3, H10, and H11 it copies the HARD record with its link; it moves into Done or Released only as such a copy (T11: the merged state from the git host; T16: the environment approval and the green post-deploy job), never on the word of an agent (TEST-FIX: SC1: the old text said both "copies the HARD record for H11" and "never moves into Released").
- **board**: Daily Scrum list and audit. Input: board through read tools, `.claude/process.json`. Output: deviation list, batched comments after one yes. Checks: WIP, age against the SLE, blocked over 2 days, moves outside the process and their actor, review queue, items that wait for a person at a stop (TEST-FIX: C11).
- **cycle, mode plan**: input Ready items, last 3 throughputs, retro actions, Product Goal. Output: sprint record, Sprint field, T8 moves after the Developers' yes. Checks: `sprintcheck.py`.
- **cycle, mode review**: input sprint record, Done and Released items, metrics. Output: Review section, intake items from feedback, T18 moves, carry-over lines. Checks: Goal met recorded by a person.
- **cycle, mode retro**: input metrics, review files, final-gate proposals. Output: 1 to 3 chore items with an owner; a PR to `## Process` with an ADR. Checks: `processcheck.py`.
- **process-setup**: the Layer 4 step. Output: the files of 4.2. Checks: `processcheck.py`; shows each file before the write.
- Scripts, each with a test file: `workguard.py` (dispatcher), `movecheck.py` (with the WIP count), `sprintcheck.py`, `readycheck.py`, `flowmetrics.py`, `processcheck.py` (prototype exists in the internal work folder `_tools`), and `decisionlog.py` (ALIGN: G8).
- Depends on (VAL-FIX: F-23): `delivery-flow:flow` and `flowstate.py` (plan phase 1), `delivery-flow:prepare-release` (plan phase 4) [S51]; none exists in the repo today. Changes to existing skills: backlog-push, to-backlog, refine, user-story split, `backlogtree.py` split check, bug-item, build, dev-setup:setup.

## Layer 4: Setup

### 4.1 Questions (one message, each with the recommended answer [S53])

1. Work process: AI-assisted Scrum, when the team plans one Sprint ahead, has one PO, and has at least 2 people.
2. People by name: PO, SM, Developers, reviewers, designer, tech lead, release approver. The agent identity: it pushes as the starting Developer; it has no merge right. DEFAULT (owner may change): setup names at least 2 reviewers who are not the same person as the Developer (one may be outside the team); when no reviewer is present, the item waits in In Review, nothing merges, and work-process:board names it to the SM when its age passes the SLE (S40 approval not by the pusher; DESIGN: safest choice, no merge without a second person) (TEST-FIX: C9).
3. Sprint length and start day: 1 week (2 to 3 people), 2 weeks (4 to 9); Daily Scrum time.
4. Tracker and board: the mapping of 3.5; create custom statuses (needs admin rights; GitLab: Premium or Ultimate and the top-level group Owner [S33]) or use labels (default on GitLab Free).
5. WIP limits: In Progress = Developers, In Review = reviewers, Refining = 5; refinement window N = 10.
6. SLE: the 85th percentile of at least 20 finished items when history exists; else a labelled best guess that the team gives (example: "85% in 5 working days") [S3] (ALIGN: C1-C4; the text said "until 3 Sprints of data").
7. Definition of Done: 2.5 plus team items [S1].
8. Agent marker: Linear Delegate [S17]; else label `agent:claude`.
9. Tracker posts: ask (recommended, as the plan [S51]; ALIGN: F1); auto covers status moves with a green check and RESULTS.
10. Release: none, prepare and stop at the approver (recommended), or pipeline [S51].
11. Grills: goal and solution on, skip with one word [S52].
12. Hard checks: the table of 4.3.

### 4.2 Files and settings that it writes (after the person's yes; never overwrite [S53])

- `.claude/rules/delivery.md`, section `## Process`: process id, names, cadence, WIP, SLE, Definition of Done, pull order. Guidance only [S18].
- `.claude/process.json`: this model with the team values.
- `.claude/settings.json`: the PreToolUse project hook workguard.py (move guard, `onFailure: "block"`); the UserPromptSubmit hook decisionlog.py (audit only, fail open); deny rules of 3.4 [S20]. The SessionStart board brief is the plugin hook (context only, cannot block [S19]). Hook scripts in `.claude/hooks/`, CI scripts in `.dev-flow/` (ALIGN: B2, B3, B9).
- `.gitignore`: `.work-process/`. `docs/sprints/` with the first record; `docs/product/goal.md` when missing.
- CI job: `processcheck.py`, `sprintcheck.py`, next to the `speclock` job [S53].
- Server and tracker rules: shown as exact commands; applied only after a yes by a person with admin rights (DESIGN).

### 4.3 Hard checks offered

| Check | Mechanism | Default |
|---|---|---|
| Move guard (mistake guard) | PreToolUse hook + move token [S19] | on |
| WIP on pull | movecheck.py --wip in the move guard [S3] | on |
| Ready check per type | readycheck.py [S53] | on |
| Final gate scripts, locked tests | workcheck.py, speclock.py, guard.py [S53] | on (exist) |
| Agent never merges or deploys; other tracker write paths | deny rules [S20] | on |
| PR approval not by author or last pusher; required checks | ruleset or branch policy [S40][S41][S44][S45] | offered; needed for the HARD proof of H10 |
| CODEOWNERS on process and guardrail files | [S42] | offered |
| Production approval by the release approver | environment required reviewer [S43][S44][S45] | offered with a pipeline |
| PO-only transition to Ready (Jira) | transition condition [S23] | offered for Jira |
| Board audit of moves and actors | work-process:board daily | on |

## Open questions (owner decisions)

- Q1 Solo developer (VAL-FIX: F-10). Recommended: allow a "solo mode" only with a fresh-agent review as a required CI check and the person's own merge; H10 is then SOFT, and `Go:` is the one human check. ALIGN: E: this is the common solo path; setup recommends Kanban for one person and warns here. Reason: GitHub excludes the last pusher from approval [S40], so one person cannot give HARD proof; the alternative is Kanban.
- Q2 Ready proof outside Jira (VAL-FIX: F-01). Recommended: accept SOFT (H3) and rely on the HARD PR review (H10). Reason: no source shows a block of a manual move on GitHub, GitLab, Linear, or Azure DevOps [S30][S39][S28].
- Q3 Blocked as a state (this design) or a flag. Recommended: state, so the time is measured [S5].
- Q4 Released as a state, or Done only for teams without a deploy step. Recommended: keep it; setup maps both to one vendor state for "Release: none".
- Q5 Hook coverage (VAL-FIX: F-01). Recommended: ship the hook only after a test in each permission mode, and read the Jira and Linear tool names from the connected servers at setup.
- Q6 Estimates: throughput count (recommended [S2]) or story points; the plugins never fill an estimate today [S53].
- Q7 Default Sprint length 1 or 2 weeks; plugin name `work-process`.
- Q8 A second incident while one expedite item is in progress (TEST-FIX: C10). T19 refuses it (at most 1 [S5]). Options: wait in Backlog; the release approver swaps the two (the first goes to Blocked); or allow 2. Recommended (ALIGN: L3; the text recommended the swap): wait in Backlog, and the override word for a start at once; the case is listed at the Retrospective. Default applied (ALIGN: L3): wait in Backlog; a start at once only with `expedite <key> over <first key>`, listed at the Retrospective.
- Q9 May the PO delegate also approve Ready on Jira (PO group condition) and the Product Goal (TEST-FIX: C9)? Recommended: yes for Ready (the delegate is in the PO group for the dates), no for the Product Goal and the Sprint cancel [S1]. Default applied: yes for Ready, H1, H2, H13, H15; no for the Product Goal and the Sprint cancel.
- Q10 Reviewer absent in a team of 2 (TEST-FIX: C9). H10 cannot happen, and In Review fills. Options: a named reviewer from another team, or wait. Recommended: name a second reviewer at setup. Default applied: at least 2 named reviewers at setup; without a reviewer the item waits in In Review.
- Q11 Agent runs at night (TEST-FIX: C11). May the agent open a draft PR before H9 so that CI runs at night? Recommended: no; CI runs on the pushed branch, and the PR waits for H9. Default applied: no PR before H9; CI runs on the pushed branch.

## Sources

S51 to S53 are internal design inputs. OPINION sources (S6 to S9) support only DESIGN choices.

- S1. The Scrum Guide (Schwaber, Sutherland). https://scrumguides.org/scrum-guide.html (2020-11).
- S2. Kanban Guide for Scrum Teams (Scrum.org). https://www.scrum.org/resources/kanban-guide-scrum-teams (2021).
- S3. The Kanban Guide v2025.5 (Coleman, Vacanti and others). https://kanbanguides.org/the-kanban-guide (2025-05-01).
- S4. The Official Guide to the Kanban Method (Kanban University). https://kanban.university/kanban-guide/ (page read 2026-12-19).
- S5. Open Guide to Kanban v2025.7. https://kanbanguides.org/open-guide-to-kanban/ (2025-07-02).
- S6. Overeem, Why isn't the Definition of Ready described in the Scrum Guide? (OPINION). https://www.scrum.org/resources/blog/why-isnt-definition-ready-described-scrum-guide (2016-09-05).
- S7. Plaskonka, Ready or Not? Demystifying the Definition of Ready in Scrum (OPINION). https://www.scrum.org/resources/blog/ready-or-not-demystifying-definition-ready-scrum (2023-09-27).
- S8. Sabine, AI Is Rewiring Scrum Teams, But Not Scrum (OPINION). https://www.scrum.org/resources/blog/ai-rewiring-scrum-teams-not-scrum (2026-03-08).
- S9. Saini, Scrum.org posts on Sprint Planning and Daily Scrum with AI agents (OPINION). https://www.scrum.org/resources/blog/how-do-sprint-planning-when-half-your-team-are-ai-agents (2026-03-15).
- S10. DORA capabilities: WIP limits, working in small batches, visual management, streamlining change approval. https://dora.dev/capabilities/ (2025-10-30 (change approval page)).
- S11. Announcing the 2024 DORA report. https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report (2024-10-23).
- S12. 2025 DORA State of AI-assisted Software Development. https://dora.dev/research/2025/dora-report/ (2025-09-23).
- S13. Faros AI, The AI productivity paradox (telemetry, 10,000+ developers). https://www.faros.ai/blog/ai-software-engineering (2025-07-23).
- S14. METR, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (RCT). https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (2025-07-10).
- S15. METR, Measuring AI Ability to Complete Long Tasks. https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ (2025-03-19).
- S16. GitHub Docs, Review Copilot's changes / About Copilot coding agent. https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/review-copilot-prs (read 2026-12-19).
- S17. Linear Docs, Agents in Linear. https://linear.app/docs/agents-in-linear (read 2026-12-19).
- S18. Claude Code Docs, Best practices. https://code.claude.com/docs/en/best-practices (read 2026-12-19).
- S19. Claude Code Docs, Hooks reference. https://code.claude.com/docs/en/hooks.md (read 2026-12-19 (Claude Code 2.1.353)).
- S20. Claude Code Docs, Configure permissions and Permission modes. https://code.claude.com/docs/en/permissions.md (read 2026-12-19).
- S21. Atlassian, What is a workflow status? (status categories). https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/ (read 2026-12-19).
- S22. Atlassian, Configure columns (Jira Software Cloud). https://support.atlassian.com/jira-software-cloud/docs/configure-columns/ (read 2026-12-19).
- S23. Atlassian, Configure advanced work item workflows (conditions, validators). https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/ (read 2026-12-19).
- S24. Atlassian, Complete a sprint. https://support.atlassian.com/jira-software-cloud/docs/complete-a-sprint/ (read 2026-12-19).
- S25. Microsoft Learn, About workflow states in backlogs and boards. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories (read 2026-12-19).
- S26. Microsoft Learn, Manage Scrum process work item types and workflow. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/scrum-process-workflow (read 2026-12-19).
- S27. Microsoft Learn, Kanban overview and Set Work in Progress limits (Azure Boards). https://learn.microsoft.com/en-us/azure/devops/boards/boards/wip-limits (read 2026-12-19).
- S28. Microsoft Learn, Add a custom rule to a work item type. https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/custom-rules (2026-11-03).
- S29. GitHub Docs, About issue statuses. https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses (read 2026-12-19).
- S30. GitHub Docs, Using the built-in automations (Projects). https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations (read 2026-12-19).
- S31. GitHub Docs, About iteration fields. https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields (read 2026-12-19).
- S32. GitHub Docs, Customizing the board layout (column limit). https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout (read 2026-12-19).
- S33. GitLab Docs, Work item status. https://docs.gitlab.com/user/work_items/status/ (read 2026-12-19).
- S34. GitLab Docs, Issue boards. https://docs.gitlab.com/user/project/issue_board/ (read 2026-12-19).
- S35. GitLab Docs, Iterations. https://docs.gitlab.com/user/group/iterations/ (read 2026-12-19).
- S36. Linear GraphQL schema, WorkflowState.type. https://github.com/linear/linear/blob/master/packages/sdk/src/schema.graphql (read 2026-12-19).
- S37. Linear Docs, Cycles. https://linear.app/docs/use-cycles (read 2026-12-19).
- S38. Linear Docs, Triage. https://linear.app/docs/triage (read 2026-12-19).
- S39. Linear Docs, GitHub integration (pull request automations). https://linear.app/docs/github (read 2026-12-19).
- S40. GitHub Docs, Available rules for rulesets. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets (read 2026-12-19).
- S41. GitHub Docs, About protected branches. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches (read 2026-12-19).
- S42. GitHub Docs, About code owners. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners (read 2026-12-19).
- S43. GitHub Docs, Managing environments for deployment. https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment (read 2026-12-19).
- S44. GitLab Docs, Merge request approval rules; Deployment approvals. https://docs.gitlab.com/ee/user/project/merge_requests/approvals/rules.html (read 2026-12-19).
- S45. Microsoft Learn, Branch policies; Pipeline deployment approvals. https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies (2026-11-09).
- S46. DORA, software delivery performance metrics (Harvey). https://dora.dev/guides/dora-metrics/ (2026-01-05).
- S47. Vacanti, Vallet, Actionable Metrics at Siemens Health Services (weak evidence). https://www.agilealliance.org/wp-content/uploads/2016/11/ActionableMetricsAtSiemensHealthServices.pdf (2016).
- S48. Anthropic, How AI is Transforming Work at Anthropic (self-report). https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic (2025-12-02).
- S49. Shen, Tamkin, How AI Impacts Skill Formation (arXiv 2601.20245). https://arxiv.org/abs/2601.20245 (2026-01-28).
- S50. Linear Docs, Insights (cycle time, lead time). https://linear.app/docs/insights (read 2026-12-19).
- S51. Internal plan: one workflow /flow, plan-final-v2 (stages, step vocabulary, way of working, release). internal note, not published: round2/plans/plan-final-v2.md (2026-12-19).
- S52. Internal plan: revision v3, the two grills. internal note, not published: round2/plans/plan-v3-grill.md (2026-12-19).
- S53. Internal: plugin fit, what the plugins do today and the gaps (repo at 5cd3600). internal note, not published: processes/_fit/plugin-fit.md (2026-12-19).
- S54. METR, uplift update (the 2025 study is superseded; new data called an unreliable signal). https://metr.org/blog/2026-02-24-uplift-update/ (2026-02-24).
- S55. Claude Code Docs, Tools reference (AskUserQuestion behavior, askUserQuestionTimeout). https://code.claude.com/docs/en/tools-reference (read 2026-12-19).
- S56. Claude Code Docs, Subagents (AskUserQuestion is removed from every subagent). https://code.claude.com/docs/en/sub-agents.md (read 2026-12-19).
