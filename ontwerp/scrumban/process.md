# Scrumban work process (process id `scrumban`)

Date: 2026-12-19, revised after validation the same day. Status: design for the owner, not built. Machine model: `process.json` in the same folder (`processcheck.py --repo`: 0 errors, 0 warnings). Each rule cites a source (S1..S38, list at the end) or says "DESIGN: <reason>". "VAL-FIX: F-xx" marks a fix for a finding of validation.md. "TEST-FIX: <case id>" marks a fix for a finding of the walk-through in test-report.md; "DEFAULT (owner may change)" marks an answer that the walk-through applied to an open question. "ALIGN: <rule>" marks a change that follows `../common/common.md` (rules A-L). Term changes in the whole file (ALIGN: G1, G2, G3, G7, G8): the section is "## Process" (the old name had "Work" in it); the machine file is `.claude/process.json` (the old name started with "work-"); the old skills "replenish", "flow review", and "retro" are `work-process:cycle` (modes plan, review, retro); the old item check script is `readycheck.py`; the old PR text script is `prtext.py`; the Files mode line is `**Board:** <state>`. An item that the autonomous process hands over (ALIGN: handover, K3): a ready item that is not eligible (autonomous T2b) enters Ready for development with no new P3, and a request that autonomous T2 hands over at intake starts in Backlog with its records; P1 and P3 are not asked again when the requester is the PO or the deputy and the spec is unchanged (ALIGN: K4).

## Layer 0: the shared front (ALIGN: handover, 2026-12-19)

This process uses the backlog process and the hand-over of the 5 work processes unchanged. The reference is ../common/backlog-process.md (request to ready), ../common/handover.md (the one transition "Ready for development", id handover-ready), and ../common/roles.md (the role catalogue). For Backlog, Refining, Ready, and the transitions B1-B7 and handover-ready, those files and this layer replace the older text of the layers below. The own part of this process starts at the pull.

What changed in this process:
- T2 and T3 are now handover-ready. T2b and T33 are gone: an approved item is always in Ready.
- The Ready limit of 3 is now the Ready maximum: no new refinement (B1) starts at or above it. The hand-over itself has no capacity check.
- The order point (1) starts a replenishment: the PO orders the next Backlog items for refinement.
- An item that the PO takes out of Ready (B6) needs handover-ready again.

### 0.1 The shared states and transitions (the same in each process)

| State (id) | Limit in this process |
|---|---|
| Backlog (backlog) | none |
| Refining (refining) | 3 |
| Ready for development (ready) | none on entry; maximum 3: no new refinement (B1) starts at or above it; order point 1 |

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

Older id -> now: T1 -> B1; T2, T2b, T3 -> handover-ready; T33 -> P1 is now the trigger of B1; T4 -> B2; T5 -> B4; T9 -> B3; T11 -> B6; T12 -> B7.

### 0.3 The pull, the way back, and the expedite exception (own transitions)

- The pull: on demand by a developer; a replenishment (B1 for the next items) when Ready is at the order point. Who: the developer who pulls; the PO orders Ready. Commitment point: the pull into Design. Human stop: none per pull; P4 only at the order point. Each pull runs readycheck.py again.
- The way back (../common/handover.md section 4): T14, T18, each to Refining, also over its limit; the way into Ready is handover-ready again.
- The expedite exception (../common/handover.md section 5): T30, from Backlog, by the incident owner.

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| T10 | Ready for development -> Design (Ladas "specify" column) | pull: a developer types '/flow <key>' for the top Ready item that the board brief names, when Design is under its limit and the in-process total is under its cap (VAL-FIX: F13) | dev | top of the Ready order, or a class-of-service reason in the move line; Design < limit and in-process total < cap; the developer's typed '/flow <key>' (decision_log, SOFT; the item key is in the prompt); Files mode: the pull is the first commit on the item branch; movecheck.py counts in-process WIP over the default branch plus each open item branch. DEFAULT (owner may change): open question 13 (TEST-FIX: C12); readycheck.py exit 0 again (the item can be days old) [ALIGN: handover] | movecheck.py on the plugin path: WIP and order; refuses over the limit (exit 2). Tracker limits are soft (S21, S23, S27); a UI move is found by the daily board reconcile |
| T14 | Design (Ladas "specify" column) -> Refining | a product question changes the spec; the refine pass sets spec:draft | dev | question sent to the PO with po-questions.md; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | work-process:move: the decision reference of the return; specsync.py diff names the changed rules and move removes spec:ready when a rule changes; the way into Ready is handover-ready again |
| T18 | Build -> Refining | the item is too big (size signals of tiers.md show more than one story) or the spec is wrong; the slot is freed | dev | developer decision; product part goes to the PO; "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | work-process:move: the decision reference of the return; specsync.py diff names the changed rules and move removes spec:ready when a rule changes; the way into Ready is handover-ready again |
| T30 | Backlog -> Build | production is harmed; the incident owner confirms the hotfix route (expedite) | incident_owner | incident owner confirm: typed (SOFT) or from own tracker account (HARD); no other expedite item in process (DESIGN: max 1, S8 gives no number; VAL-FIX: F10); else a typed override of the incident owner recorded as a breach. DEFAULT (owner may change): a second expedite waits at the top of Backlog; harm is limited by a rollback by a person or the pipeline (open question 12; TEST-FIX: C10); a WIP limit may be passed by 1; the breach is recorded (S8); the expedite item may pass each column limit and the total cap by 1 at T30, T16, and T24; each pass is a breach line (S8; TEST-FIX: SC8) | movecheck.py: class expedite, 0 other expedite items in process, decision ref of the incident owner |

### 0.4 Roles and stops

| Role id of this process | Role of ../common/roles.md |
|---|---|
| po (Product owner) | product-owner |
| flow_lead (Flow lead) | flow-lead |
| dev (Developer) | software-engineer |
| reviewer (Code reviewer) | software-engineer (reviewer hat) |
| designer (Designer) | ux-designer |
| tech_lead (Tech lead) | tech-lead |
| release_approver (Release approver) | release-manager |
| incident_owner (Incident owner) | sre (incident owner hat) |
| agent (Claude Code agents) | agent |
| automation (Host and tracker automation) | automation (kept by the devops-engineer) |
| stakeholder (Stakeholder) | stakeholder (not in the catalogue) |

The stops P1, P2, and P3 are those of ../common/backlog-process.md section 10 and ../common/handover.md section 7. In the stop table of this file: H1 = P1; H2 = P2; H3 = P3. The count for one small item does not change: P1 and P3 before the pull.

Check: processcheck.py gives 0 errors and 0 warnings on process.json after this alignment. The files before it are process.md.pre-handover.bak and process.json.pre-handover.bak.

## Layer 1. Outline

**Purpose.** One team (1 to 9 people, or one developer) with Claude Code agents gets a steady flow of small items to production. The team keeps a Scrum rhythm for inspection (review, retro, a daily look at the board). It uses Kanban flow for the work: a board with WIP limits, a small ready queue, pull on a capacity signal, and planning on demand at an order point (S4, S2). /flow does the work on ONE item (Know, Story, Design, Build, Verify, Release, Learn; S35). This process adds the team level: board, states, WIP, events, metrics.

**What it is.** Scrumban has no official body; the primary text is the essay of Ladas (S4, S5). So the plugin defines its own Scrumban (DESIGN: research A 5.3). It has all 6 required elements of the Kanban Definition of Workflow, the SLE included, and the 4 flow metrics (S2; VAL-FIX: F2). It has a fixed rhythm for review and retro with a named owner (DESIGN: S4 keeps review "as in ordinary Scrum" only at the basic level; VAL-FIX: F9). It drops or renames these Scrum parts (VAL-FIX: F12): the Sprint (no fixed-scope container); Sprint Planning (replaced by replenishment on demand, E2, S4 "Level 2 Scrumban"); the Sprint Backlog; the Sprint Goal (replaced by a cycle focus with no commitment); the Increment as a Sprint result (each Done item is released alone, S5). It KEEPS the Product Goal, the Product Owner, the Definition of Done, the Daily, the Review, and the Retrospective (S1). By the Scrum Guide the result is NOT Scrum (S1).

**Choose it when** (sources): the team does Scrum now and wants to move toward continuous delivery one practice at a time (S5, "a deployment strategy for continuous delivery"). Or work arrives in mixed sizes with urgent items, and stakeholders still want a regular review (S7 classes of service, S1 review). Hypothesis, not evidence: with agents, review becomes the queue (S15, a vendor study), so the process limits Review too (VAL-FIX: F11). **Do not choose it when**: a contract or a client needs Scrum as defined (S1); stakeholders need a fixed-scope commitment per timebox (choose AI-assisted Scrum, S1 Sprint Goal); the work is pure on-demand support with no need for review or retro (choose Kanban, S2 has no events); nobody is available between intake and production (choose autonomous). Evidence for Scrumban is weak: one case with metrics (S14, no control group). Do not promise a speed gain (S33).

**Roles.** Product owner (PO, one person, Product Goal and order, S1; a named PO deputy may answer the PO stops H1 to H4 and H12 while the PO is away, and the PO stays accountable, S1 "may delegate the responsibility to others"; DEFAULT (owner may change): open question 11; TEST-FIX: C9). Flow lead (Scrum Master hat: Definition of Workflow and events, S1, S2). Developers (one accountable person per item, S1 DoD). Hats on demand: code reviewer (not the author, S26), designer, tech lead, release approver, incident owner (S35), stakeholders at the review (S1). Agents prepare, do, and check; they never decide (S1, S17, S18). One person may hold several hats (DESIGN: 1 to 9 people).

**Cadence.** Daily board walk 15 min (S1, S3). Replenishment on demand at the order point (S4). Refinement continuous (S1). Cycle Review and Retrospective every 2 weeks (DESIGN, inside "one month or less" of S1). Release on demand per item (S5, S35). Learn after release (S35).

**Board, in order:** Backlog -> Refining -> Ready -> Design -> Build -> Review -> Release -> Done; plus Removed, and In delivery for parents. Design and Build are the "specify" and "execute" columns of Ladas (S4).

```mermaid
flowchart LR
  %% ALIGN: handover: the shared front B1-B7 and handover-ready, then the pull of this process
  BL[Backlog: requests, drafts] -->|B1 P1 on record; at the order point the PO orders the next items| RF[Refining = Story stage]
  RF -->|handover-ready PO: ready key, push summary of a new item| RD[Ready for development]
  RF -.B2 park.-> BL
  RF -.B4 split or remove.-> RM([Removed])
  BL -.B3 remove.-> RM
  RD -.B5 rule changed, gap.-> RF
  RD -.B6 park.-> BL
  RD -.B7 remove.-> RM
  RD -->|T10 pull: dev types /flow key, WIP ok| DS[Design]
  DS -->|T13 grill 2, approvals, plan gate| BD[Build]
  DS -.T14 product question changes the spec.-> RF
  BD -->|T16 final gate yes, PR ready| RV[Review]
  RV -->|T24 non-author approval, merge by a person| RL[Release]
  RL -->|T27 Go, deploy, check green| DN([Done])
  RV -->|T25 spike Verdict merged| DN
  RV -.T23 changes requested.-> BD
  BD -.T18 too big.-> RF
  RL -.T40 check red, rollback: flag rolled back, new linked bug.-> RL
  RL -.T29 rollback with a merged revert.-> RM
  BL -.T30 hotfix, expedite.-> BD
  DS & BD & RV -.PO cancels: T15, T19, T26.-> RM
```

## Layer 2. Mechanics

### 2.0 Stages of /flow and board states

VAL-FIX: F17. DESIGN: one stage can span two states.

| /flow stage (S35) | Board state |
|---|---|
| Intake | Backlog (flow file at Intake) |
| Know, Story (Grill 1, item, refine, push) | Refining |
| Design (Grill 2, UX, tech design, plan gate) | Design |
| Build | Build |
| Verify | agent part (fresh review, final gate) at the end of Build; human part (PR review, CI, merge) in Review. S35 puts the final gate in Verify |
| Release | Release, then Done |
| Learn | after Done (E7) |

### 2.1 Definition of Workflow (the 6 elements of S2; VAL-FIX: F2)

| Element (S2) | This process |
|---|---|
| Unit of value | story, bug, chore, spike, hotfix. Feature and epic are parents: on the board, not counted in WIP or throughput (DESIGN: a parent is not finished by one pull). |
| Started and finished | Started = the pull from Ready into Design (the commitment point). Finished = Done (DESIGN: S2 lets the team choose). |
| States | the 10 states of 2.3. |
| WIP control | a limit per column AND a total cap for Design to Release (2.4). Exceptions are explicit (expedite, 2.5). |
| Policies | entry and exit policy per state (2.3), pull rules (2.5), the transitions (3.1). In "## Process" of `.claude/rules/delivery.md` and on the board. |
| Service Level Expectation | 85% of items in N working days, N from 2.4; shown on the board header and in "## Process" and `.claude/process.json` (S2: "visualized on the DoW"). process-setup refuses a config without it. |

### 2.2 Events

| Event | Cadence, timebox | Inputs | Outputs and where | Who decides | Preparation (skill) |
|---|---|---|---|---|---|
| E1 Daily board walk | each working day, 15 min (S1); solo: the brief only, no meeting (DESIGN) | board, age, blocked flags, review queue | action per blocked or aged item as a tracker comment; reconcile lines for moves made outside the plugin | developers; flow lead keeps time | work-process:board writes a brief: WIP per column, items over 50% and 100% of the SLE, blocked list, review queue age, mismatches (S3: age, blocked, SLE, WIP at the Daily) |
| E2 Replenishment | when Ready for development is at or below the order point (ALIGN: handover: the PO orders the next Backlog items for refinement, B1; an approved item is always in Ready, so no approved item waits in Backlog); at most once per working day (DESIGN: fewer stops); 15 min (DESIGN; S4 "fill the slots available") | Backlog order, classes, Ready level and maximum, cycle focus | the B1 order of the next items and their class in the tracker; one line in `docs/process/cycles/<date>.md` | PO | work-process:cycle (mode plan): candidate list with rule and criteria counts from the item (facts, not estimates; VAL-FIX: F14), risk, age in Backlog, fixed dates |
| E3 Refinement | continuous, while Refining is under its limit (S1); at most 3 rounds per item (S34 cycle.md) | the item, Grill 1 decisions | `spec:ready` (refine only), questions in one message | PO | product-flow:refine (fresh reviewer, INVEST, specsync) |
| E4 Cycle Review | every 2 weeks, 1 h (DESIGN: a fixed rhythm for review and retro; S4 keeps review "as in ordinary Scrum" at the basic level; no fixed scope to inspect; S1 gives 4 h for a month; VAL-FIX: F9) | flow report, release records, Learn items, focus | summary and "## Flow" in the cycle record; next cycle focus (direction, not a commitment); new items from feedback | PO (backlog changes); team (inspection) | work-process:cycle (mode review); the focus is one line with a "Check:" line in the cycle record, not a Sprint Goal; product-flow:product-goal keeps the Product Goal (VAL-FIX: F12) |
| E5 Retrospective | every 2 weeks after E4, 45 min (DESIGN; S1 gives 3 h for a month) | flow report, cycle record, the DoW | 1 to 3 actions with owner and date; a WIP, SLE, or policy change as a PR to the DoW plus an ADR | team; the change needs a non-author approval of the PR (DESIGN: a policy is code) | work-process:cycle (mode retro) (S3: inspect flow metrics, adapt the DoW) |
| E6 Release | on demand per item or batch (S5, S35 D10) | release record | Go line and check result in `docs/releases/<v or date>.md`; results comment | release approver | delivery-flow:prepare-release |
| E7 Learn | after Done: postmortem within 5 working days, feature measure 1 to 4 weeks after release (DESIGN) | flow file, release record | "## Learn" line in `docs/flow/<slug>.md`; one backlog item per finding | PO; incident owner for a hotfix | delivery-flow:operate |

End of a cycle: nothing moves. Items keep their state and age; the Cycle Review lists the items in process with their age (DESIGN: Ladas level 2 decouples planning from the iteration, S4). Jira: use a Kanban board without sprints, so no "complete sprint" step moves work (S21). Linear cycles and GitLab iterations are optional; when used, open items roll over (S29, S27).

### 2.3 States (starting WIP limits for a team of 3; 2.4 gives the rule)

| State | Category | WIP | Entry policy | Exit policy | Owner |
|---|---|---|---|---|---|
| Backlog | backlog | none | A new request: a flow file with "**Board:** backlog", or a tracker item that a person made (spec:draft) [ALIGN: handover]; A parked item (B2, B6), or an item that a rule of the process sends back; It is an option: no commitment, and the PO can remove it at no cost [BP2] | B1 to Refining: P1 on record, Refining below its limit, Ready below its maximum; B3 to Removed: only the PO, with a reason; A hotfix leaves by the expedite transition of the process (handover.md section 5) | PO |
| Refining | backlog | 3 | B1 from Backlog; B5 from Ready; the way back from development (handover.md section 4), also over the limit [ALIGN: handover]; The flow file has the route line and the Grill 1 answers or the skip line | handover-ready to Ready: the contract of handover.md section 2 (readycheck.py exit 0) and the "ready <key>" of the PO; B2 to Backlog (park, or 3 refine rounds with open questions); B4 to Removed (split or remove); A feature or an epic leaves by the parent transition of the process | PO |
| Ready for development | ready | none on entry; maximum 3 for the start of refinement | The first time only by the transition handover-ready [ALIGN: handover]; Back from the pull state of the process when nobody started the item (the reverse of the pull, for example the end of a Sprint): no new approval, and readycheck.py runs again at the next pull; The contract of handover.md section 2 is true; nobody started; the process has not pulled the item yet | The pull of the process (handover.md section 6); readycheck.py runs again at the pull; B5 to Refining (a rule changes, a gap, or a stale record); B6 to Backlog (park); B7 to Removed | PO |
| Design | in_progress | 1 | the developer typed `/flow <key>`: commitment point, cycle time starts (S2; DESIGN) | Grill 2; UX "Approved:" and tech "Accepted:" where needed; plan gate for medium and large (S35) | developer |
| Build | in_progress | 2 | run.md past the plan gate; locked tests (S34) | final gate: `workcheck.py --final` and `speclock.py check` exit 0, 0 open blocking findings, yes to "Approve, and open the pull request?" (S35). The PR opens ready for review only when Review is under its limit; else as a draft, and the item stays in Build with the flag "waiting for review" (VAL-FIX: F6) | developer |
| Review | review | 1 | PR ready for review, linked with "Refs <key>" (VAL-FIX: F16) | a person merged after a non-author approval and green required checks (S26, S28, S24); solo: 2.11. Release under its limit; a merge over it cannot be stopped by the board, so the reconcile records a breach and nobody merges again until under the limit (VAL-FIX: F6). Spike goes to Done | reviewer |
| Release | in_progress | 1 | merged; release record drafted (S35 D10) | Go, deploy, post-deploy check green: the board moves to Done at once; only the results comment waits for the posts yes (VAL-FIX: F19) | release approver |
| In delivery | in_progress | - | parent split into pushed children | all children closed and the PO accepts the outcome (DESIGN) | PO |
| Done | done | - | Definition of Done (2.10) | none: a later problem is a new linked request (S35 loop 6) | PO |
| Removed | removed | - | PO decision with a resolution (S1, S23) | none: returning work is a new linked item (DESIGN) | PO |

Every non-terminal state has an exit back or to Removed (3.1). A blocked item stays in its column with the blocked flag and counts against the limit (S7; S2 "unblocking blocked work"; DESIGN: a Blocked column hides WIP). A returned item (T23, T28) goes back to Build even over the limit; nobody pulls until Build is under it again (DESIGN: finish before start, S13). The same rule holds for a return into Refining (T14, T18): the item enters even over the limit, and nobody starts a new refinement (B1) until Refining is under it again (TEST-FIX: SC6). A return never resets the age: Work Item Age and Cycle Time count from the first pull into Design (DESIGN: S2 "started" is the commitment point; a reset hides an aging item; TEST-FIX: SC6). A developer whose own run waits for a person (the final gate H9 after a night run, for example) sets no blocked flag: the item is not blocked, and its age goes on (TEST-FIX: C11).

### 2.4 Starting WIP limits, SLE, and the Little's Law check (VAL-FIX: F3, F18)

Little's Law (S13): average cycle time = average WIP / average throughput, over a FINISHED period, and only when its assumptions hold (no aging items, starts equal finishes). S13: "we are in the measurement business, not the forecasting business". So the process does not compute the limits from a target. It starts with simple per-person values and calibrates them from measured data.

Starting values (all DESIGN, labelled "starting values, calibrate at the first retro" in the setup output; S9: "If limits are always achieved, lower them"):

| Value | Rule for N people | Reason |
|---|---|---|
| Build | ceil(2N/3) | about 1.5 items per person in process in total: lower than Azure's "two to three items per team member in a stage" (S23), because S13 says lower WIP first |
| Design, Review, Release | ceil(N/3) each | short stages; Review stays small so finished work does not queue (S15 hypothesis) |
| Total cap (Design to Release) | sum of the columns; solo: 2 | solo: one active item and one waiting for review or Go |
| Ready | max(2, N); order point ceil(N/3) | a small ready queue (S4), about one item per person |
| Refining | N | refinement just in time; the same size as Ready |
| SLE N days | the team's own guess, for example "85% in 8 working days" | S2: the SLE "should be based on historical cycle time"; there is none at start |
| Recalibration | after 20 Done items: SLE = measured 85th percentile | 20 gives a usable percentile in about one month for a team of 3 |
| Aging marks | 50% and 100% of the SLE | the daily walk sees an item before it breaks the SLE (S3) |
| Little's Law gap | above 20% goes to the retro | a large gap shows broken assumptions (S13) |

Example team of 3 (the JSON values): Design 1, Build 2, Review 1, Release 1, cap 5; Ready 3, order point 1; Refining 3. Setup gives no hint from an expected throughput (ALIGN: C2, C6; the sanity hint of VAL-FIX: F3 is gone). After each finished cycle the "Little's Law check" metric compares the measured values.

### 2.5 Classes of service and pull rules

Classes (S7 archetypes): **Expedite** = hotfix, production is harmed (A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item (D12). Intake: a user report, taken in by the service desk or another person.); may pass a limit by exception, each breach recorded with its reason (S8); at most 1 in process and "by 1" are DESIGN numbers (S8 gives none; VAL-FIX: F10). The card has a class marker, not a permanent expedite lane (S8). The exception covers each move of the expedite item (T30 into Build, T16 into Review, T24 into Release): each column limit and the total cap may be passed by 1, and each pass is a breach line with the reason; the PR of an expedite item opens ready for review even when Review is full (S8: exceptions are explicit; TEST-FIX: SC8). A second expedite item while one is in process: DEFAULT (owner may change): it waits at the top of Backlog with class expedite; the incident owner limits the harm at once by a rollback (H13, a person or the pipeline) or adds the fix to the running hotfix when the cause is the same; the incident owner may start it at once only with the typed `expedite <key> over <first key>` (ALIGN: L3), recorded as a breach with the reason (S8: each exception explicit and recorded; open question 12; TEST-FIX: C10). **Fixed date** = due date field; pulled when the latest start date (due date minus the SLE) is reached. **Standard** = the PO's order. **Intangible** = chore (upgrade, refactor); at least 1 of every 5 pulls when one waits in Ready (DESIGN: keeps maintenance from starving).

Pull order (the developer types `/flow <key>` for the item that the board brief names; S2 capacity signal; VAL-FIX: F13): (1) if Review or Release is at its limit, help there first (S9 "have them help elsewhere"; S13 lower WIP); (2) expedite; (3) fixed date at its latest start; (4) top of the Ready order; (5) intangible by the 1-in-5 rule. A skip of the top item needs a reason in the move line (DESIGN).

Agents: an agent never pulls on its own; a pull needs a typed start of a person (DESIGN: human-in-the-loop rule of the owner). Each running agent session holds one item, and agent items count in WIP like all items (S2; S9 "invisible work").

### 2.6 Blocked, cancel, failed check, Learn

- **Blocked** (block and unblock in Refining, Ready, Design, Build, Review, Release: T36/T37, T38/T39, T31/T34, T20/T21, T32/T35, T40/T41; VAL-FIX: F7): flag on with a class: waiting for PO, review, CI, release approver, external, other. Backlog and parents have no flag (DESIGN: not started, no age). Comment with "since" and a next check date. The daily walk acts on each one (S3, S7).
- **Cancel** (T8, B3, B7, T15, T19, T26, and B4, also after a return from Build by T18; TEST-FIX: SC6): only the PO (the incident owner for a hotfix). Started work: the branch stays, a draft PR is closed, run.md gets step "cancelled", the flow file gets "Closed: cancelled" (DESIGN).
- **Failed post-deploy check** (T40, T29; ALIGN: D1-D6): a person or the pipeline rolls back, never the agent (S35 safety floor 5). A NEW bug item with "source: <key>" enters Backlog, as expedite when production is harmed (S35 loop 6: a new request, not a reopen). Fix forward (default): the item stays in Release with the blocked flag "rolled back" (T40), the item and its linked fix count as one item in Release (Release has WIP 1), nobody gives another Go until the fix is merged, and the next Go covers both (T41, T27). Revert (`rollback <key> revert`, and the revert PR merged with its own review): the item goes to Removed with resolution "rolled back" (T29). Done keeps one meaning: in production with a green check.
- **Learn** (E7): after Done, never before it (DESIGN: Learn needs time, and Done must not wait). Owner: the PO (feature measure) or the incident owner (postmortem). Place: "## Learn" in `docs/flow/<slug>.md` and one backlog item per finding. The next Cycle Review shows the open Learn items.
- **Git (round 3, 2026-12-20; ALIGN: D10).** The full rule table, with the owner decisions D4-D8 and source GIT, is in [git.md](git.md). In short: one branch `<type>/<key>-<slug>` for each item from an up-to-date main, an own worktree with its own port and test database for each agent or parallel item (D7), squash merge by a person (D4), main merged into an open pull request and never a force push by the agent (D5), and a tag at the Go. A hotfix (T30) is fixed on main by a normal pull request; when Release holds items without a Go, the fix is then cherry-picked with `-x` onto `release/<production tag>` and released from there (D6). A bug goes through Ready as a bug item and is fixed on `fix/<key>-<slug>` with the test of the broken rule first; a bug found in the work is "in this run" (a commit on the same branch) or a new item (common L2).

### 2.7 Metrics

| Metric | Definition | Source | By |
|---|---|---|---|
| WIP | items started and not finished, per column and in total | S2 | script |
| Throughput | items to Done per week; parents not counted | S2 | script |
| Work Item Age | time since the pull, per item; marks at 50% and 100% of the SLE (marks DESIGN) | S2 | script |
| Cycle Time | first pull into Design to Done, working days; a return (T14, T17, T18, T23, T28) does not reset it (TEST-FIX: SC6) | S2 | script |
| SLE | 85% within N working days; N is a starting guess, then the measured 85th percentile after 20 Done items (2.4; VAL-FIX: F3) | S2 | script |
| Little's Law check | after a finished cycle: avg WIP / avg throughput against the measured avg cycle time; valid only when its assumptions hold; never a forecast (VAL-FIX: F3) | S13 | script |
| Ready level | items in Ready against the order point | S4 | script |
| Review queue age | time in Review before the first human review | S15 | script |
| Blocked time | days with the flag on, per class | S7 | script |
| Expedite and breaches | count per cycle, each with its reason | S8 | script |
| Change fail rate (items) | share of releases with a failed post-deploy check | S12 | script |

History source (DESIGN, one rule for all trackers): each move writes a move line comment "Board: <from> -> <to> | <time UTC> | by <person> (decision <ref>) | <reason>". The comment read tools exist for all five trackers (S34 section 3). Jira and Azure DevOps also have their own cycle-time charts (S21, S23); the script compares them. Jira puts Won't Do in the Done category, so the compare excludes the resolutions Won't Do and Duplicate (VAL-FIX: F16). In Files mode, the history is the git log of the "**Board:**" line. A move outside the plugin (UI, CLI) has no move line: the daily reconcile finds it and writes a line with "found at <time>".

### 2.8 Human stops (VAL-FIX: F8)

Each stop is a message where a named person decides. The agent prepares the evidence and waits. PO stops before work starts are 2 to 3: the intake line with Grill 1, the refine questions (only when open), and one ready message, which carries the push summary of a new item (ALIGN: handover). Proof: 2.9.

| Stop | Step | Person | Sees | Decides | Proof | Applies |
|---|---|---|---|---|---|---|
| H1 (P1) | Intake line with Grill 1 round 1, one message (S35 v3 G1); a route confirm only for hotfix, epic, new product, or a tie (S35 3.1 g) | PO; incident owner for a hotfix | route line with the quote of each signal; up to 5 goal questions with recommended answers | `ok`, answers, `route`, `skip`, `stop` | SOFT (typed) | each item; a hotfix: the incident questions only |
| H2 (P2) | Refine questions, only when open after Grill 1 and the decisions search (S34 refine step 4) | PO | one message: each question with options and a recommended answer | answers | SOFT (typed) | only with a gap |
| H3 (P3) | handover-ready: ready and push, one message (S34 refine step 6, in a message of its own after H2; backlog-push step 5; ALIGN: handover) | PO | the item or its changes; the readycheck.py result; the signals; the push summary (system, mapping, duplicates) of a new item; the Ready level | `ready <key>` (ready and create; the item enters Ready for development at its place in the PO order), `change`, `split`, `park`, `remove <key> <reason>` (ALIGN: handover: the answer "Backlog only" is gone) | SOFT typed; HARD when the PO answers from the PO's own tracker account (comment or UI move; Jira condition, S22) | each item |
| H4 (P4) | Replenishment, only when Ready is at the order point (E2; ALIGN: handover) | PO | Backlog candidates with route, class, age, fixed dates | `commit <keys>`: which Backlog items start refinement (B1), their order and class | SOFT typed; HARD as a rank change by the PO's own account | batched: at the order point |
| H5 (P5) | Grill 2 with the scenario list (small), or the plan gate (medium, large; S35 v3) | developer; tech lead for a large item | options, limits, scenarios, size line | `ok`, answers, `change`, `return` | SOFT (AskUserQuestion or typed) | small, medium, large; not patch, not spike |
| H6 (P6) | UX approval, UI work only (S35) | designer | mockups and states, prototype | `design <key>` ("Approved:"), `change` | SOFT typed; HARD as a comment from the designer's own tracker account | UI work only |
| H7 (P7) | Tech design acceptance, arch signal only (S35) | tech lead | options, ADR, threats | `design <key>` ("Accepted:"), `change` | as H6 | architecture signal only |
| H8 (P8) | Lock approval, high-risk rule only (S34 build) | developer | test file and scenarios of the rule | yes, change | SOFT | high-risk rule only |
| H9 (P9) | Final gate (S35) | developer | report under 250 words: tests, review, risks, undo | `pr <key>`, `change`, `return` | SOFT; the HARD check is H10 | each item |
| H10 (P10) | PR review (S26, S28, S24) | reviewer, not the author or requester | diff, review.md, CI | approve, request changes | HARD (host) | each item; solo: the agent-review check (2.11) |
| H11 (P11) | Release Go; the tracker-posts yes rides in the same message when the same person (S35 D10; DESIGN) | release approver; incident owner for a hotfix | release record: scope, rollout, rollback, post-deploy check; draft results comment | `go`, `no-go`; post `yes` or `change` | HARD (environment approval or own-account Go); SOFT typed | batched: once per release; once per hotfix |
| H12 (P14) | Remove or cancel | PO | item, started work, links | `remove <key> <resolution>`, `park`, `no` | HARD (own account) or SOFT typed | on demand |
| H13 (P12) | Rollback after a red post-deploy check | release approver | check output, rollback steps | `rollback <key>` (fix forward) or `rollback <key> revert` | the act is the person's or the pipeline's (deny rules on deploy commands) | a failed post-deploy check, or an incident |
| H14 (P13) | Policy or WIP change (E5) | flow lead and one reviewer | PR to the DoW with flow data and an ADR | approve, change | HARD (host PR approval) | batched: once per cycle |
| H15 (P15) | Parent outcome (T7) and Learn owners (E7) | PO | children, measure, findings | `accept <key>`, new items, owners | SOFT at the Cycle Review | batched: at the Cycle Review |

Moves add no stops (DESIGN): the typed `/flow <key>` is the pull (T10), the plan gate moves to Build (T13), the final gate moves to Review (T16), the Go and a green check move to Done (T27). Status and results posts come at Release (S35); the board move to Done does not wait for them (VAL-FIX: F19).

| Route (per item) | Stops | Count (ALIGN: J3: the batched Go H11 is listed apart) |
|---|---|---|
| Small story, team | H1, (H2), H3, H5, H9, H10; H11 per release | 5 (+H2 with a gap) |
| Fix (bug) | H1, (H2), H3, H5 (plan gate on a risk, else the scenario list), H9, H10; H11 per release | 5 (+H2 with a gap) |
| Hotfix | H1 (confirm; grills off), H3 (incident owner approves the hotfix item and push), H9, H10, H11 by the incident owner | 5 |
| Chore | H1, H3, H5 light, H9, H10; H11 per release | 5 |
| Spike | H1 (the question and the time box), H3, H9 (Verdict PR), H10 | 4 |
| Feature, once | H1 full with G1, H3 for all stories in one push list, H6, H7, H15; each story then H5, H9, H10; H11 per release | 5 + 3 per story |
| Solo, small story | H1, (H2), H3, H5, H9; H11 per release | 4 (+H2 with a gap) |

### 2.9 Proof of a human decision (VAL-FIX: F4)

The agent must never write an approval itself. Checked against the hooks docs and setup research A:

| Source | HARD or SOFT | Why (source) |
|---|---|---|
| (a) UserPromptSubmit hook records the typed prompt in `.work-process/decisions.jsonl` | SOFT | the harness, not the model, gives the prompt to the hook (S19). But the hook also fires on /loop and scheduled-task turns, background subagent reports, and messages from other sessions (S19), and the documented input has no field that marks a typed prompt. The file is local and git-ignored, so CI cannot check it. Deny rules on Edit and Write of `.work-process/decisions.jsonl` only (ALIGN: B9: work-process:move writes board.json and the move token) (S20) keep normal tool writes out; Bash forms are a gap |
| (b) PR review approval by a user other than the author | HARD | server side: GitHub "Require pull request reviews" (S26), GitLab "Prevent merge request creator approval" (S28), Azure DevOps minimum reviewers (S24); the requester of an agent PR cannot approve it (S31) |
| (c) tracker comment or transition by the person's own account | HARD when agents write with a separate bot account (setup Q9) and hold no token of a person: the history shows the actor, and actorcheck.py reads it (ALIGN: A3); SOFT otherwise. A Jira condition or validator blocks the transition on the server (S22). GitHub Projects and Linear: no block of a manual move found (S25, S30), but the actor record is still a proof | the server writes the actor |
| (d) AskUserQuestion answer | SOFT | the model cannot write the answer, but a PreToolUse hook or a permission host can supply answers, and askUserQuestionTimeout lets Claude go on with its own judgment (S38, S19) |
| (e) deployment environment approval | HARD | server side: GitHub required reviewers and "Prevent self-review" (S26), GitLab deployment approvals (S28, Premium), Azure DevOps approvals and checks (S24) |
| PreToolUse hook on tracker MCP tool names | SOFT as a lock | it does not stop `gh`, `az`, `glab`, `curl`, or the web UI; the daily reconcile finds such moves |
| Files mode: required CI check `boardcheck.py` | HARD for the board text | it checks transitions, WIP, and a decision ref against the base branch; it cannot prove the decision itself, so (b) is the human check |

Rule: each decision with a server record uses it (H3 and H12 from the PO's own account when the PO is not in the session; H10 = (b); H11 = (e) or (c)). Decisions inside the developer's own session (H5, H8, H9) stay SOFT, because the HARD gates (b) and (e) follow them. Acceptance test for the plugin: run a /loop turn, a background report, and a mesh message, and show that decisionlog.py does not record them as typed decisions; until it passes, (a) stays SOFT. process-setup leaves `askUserQuestionTimeout` unset, because with a timeout Claude goes on with its own judgment (S38); movecheck.py accepts as a decision ref only a typed prompt or an AskUserQuestion answer that a person gave, never an answer after a timeout. An agent run that reaches a stop at night (H5, H8, H9) waits there until the person answers (TEST-FIX: C11; ALIGN: A8). A build answer sheet counts only for H5, and only when the named developer committed it for that item key before the run (ALIGN: A9).

### 2.10 Definition of Done (S1: an item that does not meet it cannot be released)

Story, bug, chore, hotfix: merged after a non-author approval (solo: the variant of 2.11); required checks green (tests, speclock check, prtext check); in production; post-deploy check green; release note in CHANGELOG.md (under Unreleased until the version is cut, then under that version; TEST-FIX: SC1); flow file has a line for each of the 7 stages (S35 v2 M2), where Learn may say "after release: owner <name>". The results comment is posted after the yes, but Done does not wait for it (VAL-FIX: F19). Spike: Verdict or ADR merged. Parent: all children closed and the PO accepted the outcome. The team may add lines at a retro by a reviewed PR (S1).

### 2.11 Solo developer (VAL-FIX: F5)

One person holds PO, flow lead, developer, and release approver. Nobody else can approve the PR, and a ruleset that needs 1 approval blocks the merge (S26). **Solo DoD variant** (DESIGN, a weaker check, named so in "## Process"; ALIGN: E1-E6: this is the common solo path, with Release mode prepare): (1) all required checks green; (2) a required status check from a CI review job: the Claude Code GitHub Action (S37) reviews the PR in CI with its own credentials and a fresh context; S18 advises "a review by a fresh subagent that has not seen the conversation" (as quoted in research B); (3) 0 open blocking findings; (4) the person's Go (H11), as the human check after reading that review. The CI job is not a person: it lowers the risk of a self-review but does not replace a second person. Solo setup does not turn on the environment option "Prevent self-review" (S26): with one person it blocks each deploy. The Go is then the person's typed "Go:" or the environment approval without that option (TEST-FIX: C14). The readiness yes keeps its own message (S34). The daily walk is the brief only; review and retro are one 30-minute session every 2 weeks (DESIGN).

## Layer 3. Detail

### 3.1 Transitions

Moment of each hard check: before the move, inside work-process:move (HOOK or SCRIPT), unless the column says CI (the host rule blocks the merge or the deploy) or PERSON (the act itself is the person's). A check exits 2 with the reason on stderr to block; the one PreToolUse project hook workguard.py uses `onFailure: "block"`, so a crash blocks too (S19; Claude Code 2.1.295 or later); decisionlog.py fails open (ALIGN: B1, B2, B5). "SOFT" and "HARD" for a decision follow 2.9.

Host-event moves (T23, T24, T25, T29) follow an act on the code host, not a message in the session. work-process:move makes them at the next of: the developer's /flow session reads the PR or the pipeline state (review-comments for T23, the Release stage for T24 and T29), a tracker automation that sets the state (GitHub "Pull request merged" and Linear "PR merged" to Release, 3.3), or the daily reconcile (E1). The decision ref is the host record (approval, merge, pipeline run) (TEST-FIX: SC1, SC7).

| ID | From -> To | Types | Trigger | Who moves | Requires | Writes (where) | Hard check |
|---|---|---|---|---|---|---|---|
| B1 | Backlog -> Refining | all | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it (ALIGN: handover) | PO; the agent may do the move | P1 on record: "ok", answers, "skip", or "route <route>" of the PO; the split approval of the PO (B4) is the P1 of each child; Refining below its limit; Ready below its maximum, when the process sets one (backlog-process.md section 9) | state Refining; route line, Grill 1 answers or "grill-goal: skipped by <name> (<date>)" | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum |
| B2 | Refining -> Backlog | all | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions (ALIGN: handover) | PO; the agent may do the move | the decision of the PO, or the cap report of cycle.md | state Backlog; reason and the open questions | none |
| B3 | Backlog -> Removed | all | The PO declines or removes the item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO with a reason | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| B4 | Refining -> Removed | all | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | split: each child exists, pushed after the yes of the PO to the exact list, with a "split from" link; each child starts in Backlog; remove: the decision of the PO with a reason | state Removed (resolution split, or the reason); reason and the child keys | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO |
| handover-ready | Refining -> Ready for development | story, bug, chore, spike | The PO answers "ready <key>" to the question "Is this item ready to build?" (ALIGN: handover) | PO; the agent may do the move | the contract H1-H8 of ../common/handover.md section 2 | spec:ready (by the refine pass); the item, created by backlog-push when it is new; "Approved: <name> (<role>, <date>, <proof reference>)" and the comment "Ready for development" with the spec fingerprint, the signals, and the links; state Ready; decision "ready <key>" with its proof reference | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process |
| B5 | Ready for development -> Refining | all | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process (ALIGN: handover) | PO; the agent may do the move | the reason; for a changed rule: the decision of the PO ("change <text>" or "return <key> <reason>") | state Refining; spec:draft when a rule changes; reason | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit |
| B6 | Ready for development -> Backlog | all | The PO parks a ready item ("park <key>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO | state Backlog; spec:draft; reason | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready |
| B7 | Ready for development -> Removed | all | The PO removes a ready item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | the decision of the PO with a reason | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) |
| T6 | Refining -> In delivery | feature, epic | to-backlog or feature/epic split the parent into children and the PO says yes to the push (G4) | PO; the agent may move after the decision is recorded | children pushed after the PO push yes (decision_log, SOFT); each child starts in Backlog | tracker state; comment C1; docs/flow/<slug>.md | SCRIPT: backlog-push: no create without the human yes (S34); movecheck.py: at least one child exists |
| T7 | In delivery -> Done | feature, epic | each child is Done or Removed; the PO accepts the outcome at the Cycle Review | PO; the agent may move after the decision is recorded | all children terminal; PO approval of the outcome typed or made in the tracker UI | tracker state; comment C1; docs/flow/<slug>.md | SCRIPT: movecheck.py: no open child; approval ref present |
| T8 | In delivery -> Removed | feature, epic | the PO cancels the feature or epic | PO; the agent may move after the decision is recorded | PO decision; each open child removed or moved to another parent | tracker resolution; comment C5; tracker state | SCRIPT: movecheck.py: no open child keeps this parent |
| T10 | Ready for development -> Design (Ladas "specify" column) (ALIGN: handover: the pull) | story, bug, chore, spike | pull: a developer types '/flow <key>' for the top Ready item that the board brief names, when Design is under its limit and the in-process total is under its cap (VAL-FIX: F13) | developer; the agent may move after the decision is recorded | top of the Ready order, or a class-of-service reason in the move line; Design < limit and in-process total < cap; the developer's typed '/flow <key>' (decision_log, SOFT; the item key is in the prompt) | tracker state; comment C2; comment C1; docs/flow/<slug>.md; Board: line (flow file before push; docs/backlog/<key>.md in Files mode); .work-process/decisions.jsonl (hook, SOFT) | HOOK: movecheck.py on the plugin path: WIP and order; refuses over the limit (exit 2). Tracker limits are soft (S21, S23, S27); a UI move is found by the daily board reconcile |
| T13 | Design -> Build | story, bug, chore, spike | design done: Grill 2 answered, UX and tech design approved where needed, plan gate yes | developer; the agent may move after the decision is recorded | UX 'Approved:' when UI work; 'Accepted:' when an arch signal (decision_log has the typed approval); plan gate yes (AskUserQuestion answer logged by PostToolUse) for medium and large; run.md header past the plan gate (team: G1 approved, which approves the scenario list and the locks); the locks are written in Build (dev-flow:build step 6), so speclock.py check runs at T16, not here (TEST-FIX: SC1) | tracker state; comment C1; docs/work/<item>/; docs/work/<item>/ux-design.md; docs/work/<item>/arch.md; .work-process/decisions.jsonl (hook, SOFT) | SCRIPT: runheader.py read: step after plan gate; dev-flow guard.py blocks edits of locked tests once they are locked (TEST-FIX: SC1) |
| T14 | Design (Ladas "specify" column) -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | story, bug | a product question changes the spec; the refine pass sets spec:draft | developer; the agent may move after the decision is recorded | question sent to the PO with po-questions.md | tracker label spec:*; tracker state; comment C4 | none (logged return or flag) |
| T15 | Design -> Removed | story, bug, chore, spike | the PO cancels the item during design | PO; the agent may move after the decision is recorded | PO decision | tracker resolution; comment C5; tracker state | PERSON: tracker history actor or decision_log shows the PO |
| T16 | Build -> Review | story, bug, chore, spike, hotfix | final gate passed and the developer typed yes to 'Approve, and open the pull request?'; the PR opens ready for review and Review is under its limit (VAL-FIX: F6) | developer; the agent may move after the decision is recorded | workcheck.py --final exit 0; speclock.py check exit 0; 0 open blocking findings in review.md (fresh agent review); developer's yes (decision_log, SOFT; the HARD check is the PR approval in T24); Review under its limit; else the PR opens as a draft and T20 sets 'waiting for review' in Build; PR text uses 'Refs <key>', never a closing keyword (VAL-FIX: F16); expedite: opens ready for review even when Review is full, recorded as a breach (TEST-FIX: SC8); after a return by T23 the trigger is the end of review-comments or process-review (no blocking comment open, fix diff reviewed, commits pushed) and the re-request of the review; the PR is already open, so there is no second 'open the pull request?' question; Review under its limit, else the PR goes back to draft with 'waiting for review' (TEST-FIX: SC7) | tracker state; comment C1; tracker link; docs/work/<item>/ | SCRIPT: workcheck.py --final and speclock.py check exit 0 before the PR step; the same checks plus prtext check (no Closes/Fixes keyword) run as required CI checks on the PR |
| T17 | Build -> Design | story, bug, chore, spike | the plan conflicts with the design record, or a design decision is missing | developer; the agent may move after the decision is recorded | finding with evidence | tracker state; comment C4 | none (logged return or flag) |
| T18 | Build -> Refining (ALIGN: handover: way back, ../common/handover.md section 4) | story, bug | the item is too big (size signals of tiers.md show more than one story) or the spec is wrong; the slot is freed | developer; the agent may move after the decision is recorded | developer decision; product part goes to the PO | tracker state; tracker label spec:*; comment C4 | none (logged return or flag) |
| T19 | Build -> Removed | story, bug, chore, spike, hotfix | the PO (or the incident owner for a hotfix) cancels the item | PO; the agent may move after the decision is recorded | PO decision | tracker resolution; comment C5; tracker state | PERSON: tracker history actor or decision_log shows the PO |
| T20/T21, T31/T34, T32/T35, T36/T37, T38/T39, T41 | Build, Design, Review, Refining, Ready, Release (same state) | story, bug, chore, spike; hotfix in Build, Review, Release; feature and epic in Refining | blocked (T20, T31, T32, T36, T38): the item waits for the PO, a reviewer, CI, the release approver, an external party, or another person (VAL-FIX: F7); unblocked (T21, T34, T35, T37, T39, and T41 for Release): the reason is gone | developer; the agent may move after the decision is recorded | blocked: blocker class named; unblocked: what changed is named | tracker field Blocked; comment C3 | none (logged return or flag) |
| T22 | Build -> Build | story, bug, chore | bug found inside the running item, and the developer answers 'in this run' to the one question (code inside the diff) | developer; the agent may move after the decision is recorded | developer typed 'in this run' (decision_log, SOFT); the code is inside the diff (S35 loop 7); a regression test that fails first and a line in run.md; the Behaviour spec and spec.md stay unchanged, because the build does not change a rule of the PO's spec (dev-flow:build SKILL.md:10); a fix that needs a rule change is a product question to the PO and returns by T18 (TEST-FIX: SC3) | docs/work/<item>/; comment C4 | none (logged return or flag) |
| T23 | Review -> Build | story, bug, chore, spike, hotfix | a reviewer requests changes, a blocking finding, or a red required check | reviewer; the agent may move after the decision is recorded | the review or CI result (host) | tracker state; comment C4 | none (logged return or flag) |
| T24 | Review -> Release | story, bug, chore, hotfix | a person merged the PR after an approval by a non-author and green required checks | reviewer; the agent may move after the decision is recorded | PR approval by a non-author (host rule, HARD); solo variant: required CI review job (S37) instead (VAL-FIX: F5); required checks green: tests, speclock check, prtext check, boardcheck (Files mode); merge done by a person, never by the agent; Release under its limit; a merge over it is recorded as a breach by the daily reconcile (VAL-FIX: F6) | tracker state; comment C1; docs/releases/<v>.md; CHANGELOG.md; host PR approval (HARD) | CI: host rule: GitHub ruleset or branch protection 'Require pull request reviews' + 'Require status checks'; GitLab approval rules + 'Pipelines must succeed' + 'Prevent merge request creator approval'; Azure DevOps branch policy 'minimum number of reviewers' + build validation; solo: required status check from the CI review job |
| T25 | Review -> Done | spike | the Verdict or ADR PR is merged after a non-author approval; no code ships | reviewer; the agent may move after the decision is recorded | PR approval by a non-author; the answer meets the question (fresh reviewer) | tracker state; comment C1; docs/flow/<slug>.md; host PR approval (HARD) | CI: host approval rule as in T24 |
| T26 | Review -> Removed | story, bug, chore, spike, hotfix | the PR is closed without merge on the PO's decision | PO; the agent may move after the decision is recorded | PO decision | tracker resolution; comment C5; tracker state | PERSON: tracker history actor or decision_log shows the PO |
| T27 | Release -> Done | story, bug, chore, hotfix | Go by the release approver, deploy, post-deploy check green; the board moves to Done at once; the results comment waits for the posts yes, which rides with the Go message when the same person (VAL-FIX: F19, F8) | release approver; the agent may move after the decision is recorded | Go: the environment approval on the host (HARD; the incident owner for a hotfix, so setup adds the incident owner as a required reviewer of the production environment next to the release approver; TEST-FIX: SC8) or 'Go' from the release approver's own tracker account (HARD) or typed 'Go:' in the session (SOFT); post-deploy check green; results comment: posted after the yes (Tracker posts: ask) - not needed for the move to Done | tracker state; comment C1; docs/releases/<v>.md; comment C6; host environment approval (HARD); .work-process/decisions.jsonl (hook, SOFT) | CI: host environment rule: GitHub environment 'Required reviewers' + 'Prevent self-review'; GitLab protected environment approvals; Azure DevOps 'Approvals and checks'; then the post-deploy check job |
| T28 | Release -> Build | story, bug, chore, hotfix | a check before Go (staging, smoke) is red; fix in the same item | developer; the agent may move after the decision is recorded | check output | tracker state; comment C4 | none (logged return or flag) |
| T29 | Release -> Removed | story, bug, chore, hotfix | the post-deploy check fails; a person or the pipeline rolls back; the release approver chooses the revert; the work comes back as a new linked request (ALIGN: D4b; fix forward keeps the item in Release with the flag "rolled back", T40) | release approver; the agent may move after the decision is recorded | rollback done by a person or the pipeline, never by the agent; `rollback <key> revert` and the revert PR merged with its own review; new bug item with 'source: <key>' in Backlog (expedite when production is harmed) | tracker resolution; comment C5; docs/releases/<v>.md; new backlog item | PERSON: rollback is a person or pipeline action (S35 safety floor 5); deny rules for deploy commands in .claude/settings.json |
| T30 | Backlog -> Build (ALIGN: handover: the expedite exception) | hotfix | production is harmed; the incident owner confirms the hotfix route (expedite) | incident owner; the agent may move after the decision is recorded | incident owner confirm: typed (SOFT) or from own tracker account (HARD); no other expedite item in process (DESIGN: max 1, S8 gives no number; VAL-FIX: F10), or a typed override of the incident owner recorded as a breach (DEFAULT (owner may change): open question 12; TEST-FIX: C10); a WIP limit may be passed by 1; the breach is recorded (S8) | tracker state; tracker field Class; comment C2; comment C1 | HOOK: movecheck.py: class expedite, 0 other expedite items in process, decision ref of the incident owner |
| T40 | Release -> Release | story, bug, chore, hotfix | blocked in release: the item waits for the PO, a reviewer, CI, the release approver, an external party, or another person (VAL-FIX: F7); also the flag "rolled back" after a failed post-deploy check with a rollback (ALIGN: D4a) | developer; the agent may move after the decision is recorded | blocker class named | tracker field Blocked; comment C3 | none (logged return or flag) |

### 3.2 Comment templates (tracker comments; in Files mode a "## Log" list in the item file)

- **C1 move:** `Board: <from> -> <to> | <time UTC> | by <person> (decision <log ref or tracker actor>) | <reason or "top of order">`; **C2 start:** `Started by <person> with agent session <id>. Branch <b>. Work folder docs/work/<item>/. Flow file docs/flow/<slug>.md. SLE: <N> days, due by <date>.`
- **C3 blocked:** `Blocked: <class>. Waiting for <who or what>. Since <time>. Next check <date>.` and `Unblocked: <what changed> (<n> days blocked).`; **C4 return:** `Back to <state>: <reason>. Found by <who>. Evidence: <file or link>.`
- **C5 removed:** `Removed by <PO>: <resolution>. Started work: <branch kept, PR closed, run.md cancelled>. Linked: <keys>.`; **C6 results (at Release, after the yes):** `Done: <what changed>. PR <link>, merge <sha>. Tests <n> of <n>. Review: <result>. Release note: <line>. Post-deploy check: <result>. Undo: <how>.`
- **C7 decision (the person's own account, HARD proof):** `ready: <key>` (ALIGN: handover) / `Go` / `Remove: <resolution>` (VAL-FIX: F4)

### 3.3 Tracker mapping

| State | Jira (Kanban board, no sprints) | Azure DevOps (Agile process) | GitHub (Project Status field) | GitLab (label lists) | Linear | Files |
|---|---|---|---|---|---|---|
| Backlog (ALIGN: handover) | Backlog (status category To Do) | New (Basic process: To Do), board column Backlog | Project field Status: Backlog | status Backlog (category To do) | Backlog (type backlog) | **Board:** backlog |
| Refining (ALIGN: handover) | Refining (custom status, category To Do) | New (Basic: To Do) + tag spec:draft, board column Refining | Project field Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| Ready for development (ALIGN: handover) | Ready (custom status, category To Do) | Scrum process: Approved; Agile and Basic process: New (To Do) + tag spec:ready, board column Ready | Project field Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| Design | Design (custom, In Progress category) | Active, column Design (In Progress) | Project Status 'Design' (issue status In progress) | label list 'flow-design' | Design (custom, Started) | **Board:** design |
| Build | In Progress | Active, column Build (In Progress) | Project Status 'Build' (issue status In progress) | label list 'flow-build' (status In progress) | In Progress (Started) | **Board:** build |
| Review | In Review (custom, In Progress category) | Active, column Review (In Progress) | Project Status 'In review' (issue status In review) | label list 'flow-review' | In Review (Started) | **Board:** review |
| Release | Ready to Release (custom, In Progress category) | Resolved, column Release (Resolved) | Project Status 'Release' (issue closed only at Done) | label list 'flow-release' | Releasing (custom, Started) | **Board:** release |
| In delivery | In Progress (feature/epic) | Active (Feature/Epic) | Project Status 'In delivery' (parent issue with sub-issues) | epic or parent work item open | project or parent issue In Progress | **Board:** in-delivery |
| Done | Done (right-most column) | Closed (Completed) | Project Status 'Done', issue closed as completed | Closed (status Done) | Done (Completed) | **Board:** done |
| Removed (resolution Won't do, Duplicate, Split, Rolled back; Split and Rolled back map to the vendor's Won't do or Not planned with the C5 comment; TEST-FIX: SC5) | Done + resolution Won't Do / Duplicate | Removed (Removed) | issue closed as Not planned or Duplicate | Closed (status Won't do or Duplicate) | Canceled (Canceled; Duplicate) | **Board:** removed (<resolution>) |

Item types (VAL-FIX: F16):

| Type | Jira | Azure DevOps (Agile) | GitHub | GitLab | Linear | Files |
|---|---|---|---|---|---|---|
| story | Story | User Story | issue, label story | issue, label story | issue | item file |
| bug | Bug | Bug | issue type Bug | issue, label bug | issue, label Bug | item file |
| chore | Task, label chore | User Story, tag chore (DESIGN: the states of Task are not verified, research A section 8, so Release could fail to map) | issue, label chore | issue, label chore | issue, label chore | item file |
| spike | Task, label spike | User Story, tag spike (same reason) | issue, label spike | issue, label spike | issue, label spike | item file |
| hotfix | Bug, label hotfix, Class expedite | Bug, tag hotfix | issue type Bug, label hotfix | issue, labels bug and hotfix | issue, labels Bug and hotfix | item file |
| feature, epic | as backlog-push mapping.md maps the levels of the project (S34) | same | same | same | same | parent file |

| Topic | Jira | Azure DevOps | GitHub | GitLab | Linear | Files |
|---|---|---|---|---|---|---|
| WIP limit | column constraint, soft (S21) | column WIP limit, soft (S23) | none found: movecheck and the brief | list limit, soft (S27) | none found: movecheck and the brief | boardcheck.py, required CI check |
| Blocked, class, order | flag; field Class; rank | Blocked field or tag; class tag (no permanent expedite lane, S8); stack rank | custom fields Blocked, Class; project order | labels flow-blocked, class-*; list order | label; manual sort | "Blocked:", "Class:" lines; docs/backlog/order.md |
| History | status changelog; control chart (S21); exclude Won't Do in compares | revisions; cycle time In Progress to Completed (S23) | move line comments | move line comments | move line comments | git log of the Board line |
| Server-side check | workflow condition and validator (S22) | branch policy, build validation, environment approvals (S24) | ruleset reviews and checks; environment required reviewers (S26) | approval rules, Pipelines must succeed, deployment approvals (S28; Premium) | none for moves (S30) | required CI check + host rules |
| Close on merge | n/a | n/a | a closing keyword in the PR closes the issue: the PR text uses "Refs <key>", and the prtext CI check fails on Closes or Fixes (VAL-FIX: F16; DESIGN) | same rule and check | set "PR merged" automation to Releasing, not Done (S30) | n/a |
| Change from the vendor default | add the custom statuses | add columns; Resolved for Release | set "Pull request merged" to Release, not Done (S25; DESIGN: merged is not in production) | create the labels | add Refining, Design, Releasing | none |

Files mode branches (DEFAULT (owner may change): open question 13; TEST-FIX: C12): the item file `docs/backlog/<key>.md` with its "**Board:**" line lives on the default branch. Moves before the pull (B1 to B7 and handover-ready; ALIGN: handover) and after the merge (T27, T29) are board-only commits that work-process:move writes; when the default branch needs a PR, they go in a board PR that the PO merges, and that merge by the PO's own account is the HARD proof of H3, H4, and H12. Moves from the pull to the merge (T10 to T24) are commits on the item branch and reach the default branch with the merge. movecheck.py and boardcheck.py count the in-process WIP over the default branch plus each open item branch (`git for-each-ref refs/remotes`), so an item in Design or Build counts before its merge.

Tool names: the repo names only create, read, and comment tools (S34 section 3). The setup finds the state-move tools for Jira, Linear, and GitLab with a tool search and writes them into `.claude/process.json` (open question 3).

### 3.4 Plugin mapping

| Step | Skill | Status | Note |
|---|---|---|---|
| B1, E2 | delivery-flow:flow; work-process:move; work-process:cycle (mode plan) | new | flow: Intake, Grill 1 round 1 with the route line, Know, Grill 1 round 2 (S35 v3); move: the one writer of board moves, runs movecheck.py, writes c_move; cycle: order point check, candidate list, one message to the PO, the B1 order of the next items (ALIGN: handover) |
| handover-ready, E3 | product-flow:refine; product-flow:backlog-push; product-flow:to-backlog | change; exists | refine: refine pass, 3-round cap, sets spec:ready only after "ready <key>"; the readiness message may also show the push summary (VAL-FIX: F8; shared/refine.md, sync_shared.py); backlog-push: Files mode adds a separate 'Board:' line, never reuses '**Status:**', accepts the readiness yes as the step 5 approval when that message showed the exact list (VAL-FIX: F8); to-backlog: accept chore and spike as items (today 'No tasks', to-backlog SKILL.md:56), write the checks table or the question and time box; readycheck.py runs in work-process:move (ALIGN: handover) |
| B4, T6, T7 | product-flow:user-story; product-flow:feature; product-flow:epic; work-process:cycle (mode review) | change; exists; exists; new | user-story split mode: size rule 'fits the SLE' instead of 'one sprint' (story-rules.md:46); feature with stories, push after G4; epic with features; T7: cycle review shows parents whose children are all closed, the PO accepts the outcome |
| T10 | dev-flow:build; delivery-flow:flow | change; new | build: pull of the next Ready item when no key is given (today build needs an argument, build SKILL.md:4); '/flow <key>' is the pull, it calls work-process:move with the typed start as decision ref (VAL-FIX: F13: no 'next') |
| T13 | ux-design:ux-design; delivery-flow:tech-design; dev-flow:build; dev-team:deliver-story | exists; new; exists; exists | 'Approved:' line; 'Accepted:' line on an arch signal (S35 D8); plan gate and locks (steps 3 to 5); large items: G1 is the plan gate |
| T16 | dev-flow:build; work-process:process-setup | exists; new | final gate, flow asks 'Approve, and open the pull request?' (S35 v2); prtext check in CI: PR text uses 'Refs', no closing keyword (VAL-FIX: F16) |
| T20, T38, E1 | work-process:board | new | sets and clears the blocked flag with the class in every started or queued state (VAL-FIX: F7); daily brief: WIP per column, age against the SLE, blocked list, review queue age, reconcile |
| T22, T29, T30 | delivery-flow:flow; product-flow:bug-item | new; change | the one question 'in this run or a new item?'; bug-item: new bug item and the new linked request after a rollback with a 'Source: <key>' link line (today only 'Found in: <version, browser, or environment>', bug-item SKILL.md:73; S35 loop 6 "linked with source:"; TEST-FIX: SC4); hotfix form: 1 broken rule, severity, incident link, the incident owner approves (S35 hotfix row) |
| T23 | dev-flow:review-comments; dev-team:process-review | exists | solo runs; team runs |
| T24 | work-process:move; work-process:process-setup | new | reads the merged state from the host, never merges; solo: writes the CI review job (S37) as a required status check (VAL-FIX: F5) |
| T27, E6 | delivery-flow:prepare-release; delivery-flow:update-item; dev-docs:doc-changelog | new; new; exists | release record, stop at 'Go needed from <approver>', post-deploy check (S35 D10); item status and results comment after the yes (S35 section 8); release note text |
| E4, E5 | work-process:cycle (modes review, retro); product-flow:product-goal; dev-docs:doc-adr | new; exists; exists | cycle summary and flow report; flow data, 1 to 3 actions, policy change as a PR; Product Goal kept from S1, the cycle focus is a plain line in the cycle record, not a sprint goal (VAL-FIX: F12); ADR for each policy change |
| E7 | delivery-flow:operate | new | Learn: measure, postmortem, follow-up items |

Changes to existing skills (from S34): to-backlog and backlog-push accept chore and spike (today "No tasks", C2); user-story and feature size rules read "fits the SLE" instead of "one sprint" (C1); the refine readiness message may also carry the push summary (ALIGN: handover: handover.md section 14 item 3), and backlog-push accepts that yes as its step 5 approval (shared/refine.md change, sync_shared.py; VAL-FIX: F8); backlog-push in Files mode writes a separate "**Board:**" line and never touches "**Status:**"; bug-item gets the hotfix form; dev-setup:setup gets the row "Work process". No item skill writes an estimate (C3 stays); the replenishment shows rule and criteria counts as facts (VAL-FIX: F14). `/flow <key>` is the pull; there is no "next" (VAL-FIX: F13).

New skills of a new plugin **work-process** (DESIGN: one plugin for all work processes; names shared with the Kanban and Scrum designs):

| Skill | Purpose | Input | Output | Checks |
|---|---|---|---|---|
| work-process:process-setup | wizard part (layer 4) | answers, tracker facts, history | "## Process" with the 6 DoW elements, `.claude/process.json`, hooks, deny rules, CI jobs (boardcheck, prtext, solo review), host rule proposals | config check: SLE present with its basis label, limits positive (VAL-FIX: F2, F3; ALIGN: C3, C6: no Little's Law hint) |
| work-process:move | the one writer of board moves | item key, target state, decision ref | state, C1 line, Board line | movecheck.py: allowed transition, WIP and cap, decision ref (SOFT log or HARD actor), readycheck.py for handover-ready (ALIGN: handover); exit 2 blocks |
| work-process:board | daily brief, blocked flags, reconcile | tracker or Files, config | brief; C3 and C1 "found" lines after a yes | age against the SLE, blocked list in all six states, review age, merge-over-limit breach |
| work-process:cycle (mode plan) | planning on demand at the order point | Ready level, Backlog order | one message to the PO; the B1 order; cycle record line | Refining limit and Ready maximum (ALIGN: handover) |
| work-process:cycle (mode review) | Cycle Review data | move history, release records, Learn items | "## Flow" and the summary; parents ready to close | flowmetrics.py: the 11 metrics |
| work-process:cycle (mode retro) | retro data and actions | flow report, cycle record, DoW | 1 to 3 actions; DoW change as a PR with an ADR | no policy change without a reviewed PR |

Scripts (standard library, one test file each): workguard.py (dispatcher), movecheck.py, readycheck.py, boardcheck.py, prtext.py, flowmetrics.py, decisionlog.py (ALIGN: G8). delivery-flow skills used: flow, tech-design, prepare-release, update-item, operate (S35 D8).

## Layer 4. Setup

/setup runs work-process:process-setup after the role and route questions (S34 section 8). One message, a recommended answer each, nothing written before the yes, nothing overwritten.

| No | Question | Recommended answer |
|---|---|---|
| Q1 | Work process: Scrum, Scrumban, Kanban, Agile, or autonomous? | Scrumban when the team does Scrum now and wants flow, or has many urgent items (Layer 1) |
| Q2 | Team size and the persons for PO, PO deputy (optional; TEST-FIX: C9), flow lead, release approver, incident owner (one person may hold several) | from git authors and the tracker; 1 person = the solo path |
| Q3 | Tracker; create the states and columns of 3.3? (needs admin rights) | the connected tracker; Files when none |
| Q4 | Starting WIP limits and the SLE guess; the wizard shows the per-person values of 2.4, labelled "starting values, calibrate at the first retro" (VAL-FIX: F3, F18; ALIGN: C1-C6: no throughput question, no Little's Law hint) | the 2.4 values; SLE = the 85th percentile of at least 20 finished items when history exists, else the labelled best guess of the team |
| Q5 | Cadence: Cycle Review and retro day, daily walk time | every 2 weeks; solo: one 30-minute session |
| Q6 | Classes of service | all four, expedite max 1 |
| Q7 | Tracker posts: ask or auto | ask (S35); the yes rides with the Go message (H11) when the same person; the move to Done never waits for it (VAL-FIX: F8, F19) |
| Q8 | Hard checks per moment: off, warn, block (table below) | the defaults below |
| Q9 | A separate bot account for agent writes to the tracker, and the PO answers H3 and H12 from the PO's own account when the PO is not in the session? | yes: the history actor then gives HARD proof (2.9, VAL-FIX: F4) |
| Q10 | Grills on (from flow-setup, S35 v3) | on, skip with one word |

Files and settings it writes:
- `.claude/rules/delivery.md`: section "## Process" (process id, states, policies, limits, cap, SLE, classes, cadence, DoD, persons). Loaded each session (S34 section 8).
- `.claude/process.json`: the same facts for the scripts and hooks, plus tracker tool names and the state map.
- `.claude/settings.json` (ALIGN: B1, B2, B5, B9, B10): project hooks UserPromptSubmit and PostToolUse (AskUserQuestion) to decisionlog.py, fail open; one PreToolUse hook workguard.py with `onFailure: "block"`, which runs movecheck.py on work-process:move, the tracker MCP move tools, and the Bash patterns `gh issue edit`, `gh project item-edit`, `az boards`, `glab issue update`; deny rules for Edit and Write of `.work-process/decisions.jsonl` and for the deploy commands of the project; the ask rule Edit(.claude/**) covers `.claude/process.json` (S19, S20). Hook scripts in `.claude/hooks/`, CI scripts in `.dev-flow/`. `askUserQuestionTimeout` is user or managed scope: setup reads it and warns (TEST-FIX: C11).
- `.gitignore`: `.work-process/`. Folders: `docs/process/cycles/`; the first ADR "Definition of Workflow" in `docs/decisions/`.
- CI: jobs for `boardcheck.py` (Files mode) and the prtext check next to the speclock job; solo: the CI review job (S37); all required on the default branch.
- Host and tracker rules: shown as the exact command or JSON, run only after a yes, read back to confirm (setup research B 7, rule 4).

| Moment | Mechanism | Default |
|---|---|---|
| Move over a WIP limit or without a decision ref | movecheck.py in PreToolUse (plugin path only) | on (block) |
| Typed decisions recorded | decisionlog.py hooks + deny rules on the log | on |
| Ready needs spec:ready and the PO's own-message yes | movecheck.py; Jira validator | on; Jira rule offered |
| Locked tests | dev-flow guard.py + speclock CI job (S34) | on |
| Merge | ruleset or branch policy: 1 non-author approval, required checks (S26, S24, S28) | offered (needs admin); solo: required checks + the CI review job of 2.11 as a required status check (S37; VAL-FIX: F5) |
| PR text | prtext check in CI: "Refs <key>", no closing keyword (VAL-FIX: F16) | on |
| Decision hook test | the acceptance test of 2.9 runs at setup; (a) is shown as SOFT until it passes (VAL-FIX: F4) | on |
| Production deploy | environment required reviewers = release approver and incident owner (any one approves; TEST-FIX: SC8); solo: without "Prevent self-review" (TEST-FIX: C14) (S26, S24, S28) | offered (tier limits) |
| Deploy commands from a session | deny rules | on |
| Board in Files mode | boardcheck.py required check | on in Files mode |
| Merged != Done | tracker automation set to Release | offered |

## Open design questions (recommended answer and reason)

1. Solo DoD variant (2.11): accept the CI review job as the replacement for a second person? Recommended: yes, marked as the weaker check, because no person exists and the Go stays human.
2. Cycle time starts at the pull into Design (chosen) or at Ready? Recommended: Design, because Ready is a queue that the PO controls (S2 lets the team choose).
3. Tracker move tools for Jira, Linear, GitLab: not in the repo. Recommended: the setup finds them by a tool search and the hook covers only what it found; the reconcile covers the rest.
4. Can decisionlog.py tell a typed prompt from a self-started turn? Recommended: treat (a) as SOFT until the acceptance test of 2.9 passes (S19 lists the self-started turns).
5. DESIGN timeboxes (2 weeks; 1 h review; 45 min retro): accept? Recommended: yes, then calibrate at the first retro.
6. CLOSED by ALIGN: D (one rule for all processes): fix forward keeps the item in Release with the flag "rolled back"; a merged revert sends it to Removed; the fix is always a new linked bug (S35 loop 6). The owner question is in `../common/open-questions.md`.
7. Cycle focus (a line, no commitment): keep? Recommended: keep, because the review needs a direction to inspect against (S1 review purpose), and the Product Goal stays.
8. One plugin "work-process" for all 5 processes? Recommended: yes, one /setup choice and shared scripts.
9. The ready-and-push message (H3) changes shared/refine.md and backlog-push (VAL-FIX: F1, F8; ALIGN: handover: kept as handover.md section 14 item 3; the Ready position and the answer "Backlog only" are gone). Recommended: accept, because it removes 1 to 2 PO stops per item and keeps the readiness question in a message of its own after the refine questions.
10. Tracker posts default: "ask" riding with the Go (chosen) or "auto" after the Go (validator F8)? Recommended: "ask" riding with the Go, because S35 sets ask as the default and the ride costs no extra stop.
11. PO absent at a stop (TEST-FIX: C9): may a named PO deputy answer H1 to H4 and H12? Default applied: yes, when setup names one (Q2); each move line says "by <deputy> for <PO>"; without a deputy the item waits in its column with the blocked flag "waiting for PO" and the daily walk shows its age. Reason: S1 lets the PO delegate and keeps the PO accountable; an agent never decides for the PO.
12. A second expedite while one is in process (TEST-FIX: C10)? Default applied: it waits at the top of Backlog; harm is limited by a rollback by a person or the pipeline; the incident owner may start it only with the typed `expedite <key> over <first key>`, recorded as a breach (ALIGN: L3). Reason: S8 asks for explicit, recorded exceptions; the safest choice keeps one hotfix in the pipeline at a time.
13. Files mode: where does the "**Board:**" line live (TEST-FIX: C12)? Default applied: on the default branch for moves before the pull and after the merge (board-only commits or a board PR that the PO merges), on the item branch from the pull to the merge; WIP is counted over all open item branches. Reason: one record in git, no unreviewed branch, and the PO's own merge gives the HARD proof that Files mode has no tracker for.

## Sources

| Id | Source | Date |
|---|---|---|
| S1 | The Scrum Guide (Schwaber, Sutherland), https://scrumguides.org/scrum-guide.html | 2020-11 |
| S2 | The Kanban Guide v2025.5 (Coleman, Vacanti et al.), https://kanbanguides.org/english/ | 2025-05-01 |
| S3 | Kanban Guide for Scrum Teams (Scrum.org; Vacanti, Yeret), https://www.scrum.org/resources/kanban-guide-scrum-teams | 2021 |
| S4 | Corey Ladas, What is Scrumban? (reprint of the 2008/2009 essay, Agile Alliance) (sections used: ready queue, order point, 'Level 2 Scrumban'; research A cites this page as its S5), https://www.agilealliance.org/glossary/scrumban/ | 2021-07-30 |
| S5 | Corey Ladas, Remarks on the Original Scrumban Essay (Agile Alliance), https://agilealliance.org/remarks-on-the-original-scrumban-essay/ | 2021-08-25 |
| S6 | The Official Guide to the Kanban Method v2.1 (Kanban University), https://kanban.university/kanban-guide/ | 2026-11 |
| S7 | The Kanban Method Glossary (Kanban University, PDF), https://kanban.university/wp-content/uploads/2023/04/The-Official-Kanban-Guide_Glossary.pdf | 2023-04 |
| S8 | John Coleman, Classes of Service in Kanban: what are they? (Scrum.org blog, OPINION), https://www.scrum.org/resources/blog/classes-service-kanban-what-are-they | 2024-01-11 |
| S9 | DORA capability: Work in process limits, https://dora.dev/capabilities/wip-limits/ | undated |
| S10 | DORA capability: Working in small batches, https://dora.dev/capabilities/working-in-small-batches/ | undated |
| S11 | DORA 2025 State of AI-assisted Software Development (v2025.2), https://dora.dev/research/2025/dora-report/ | 2025-09-23 |
| S12 | DORA software delivery performance metrics, https://dora.dev/guides/dora-metrics/ | 2026-01-05 |
| S13 | Daniel Vacanti, Little's Law for Professional Scrum with Kanban (Scrum.org whitepaper), https://scrumorg-website-prod.s3.amazonaws.com/drupal/2018-05/Little%E2%80%99s%20Law%20for%20Professional%20Scrum%20with%20Kanban.pdf | 2018-05 |
| S14 | Vacanti, Vallet, Actionable Metrics at Siemens Health Services (Agile Alliance experience report, one case), https://agilealliance.org/resources/experience-reports/actionable-metrics-siemens-health-services/ | 2014/2016 |
| S15 | Faros AI, The AI Productivity Paradox (vendor study, 1,255 teams), https://243608892.fs1.hubspotusercontent-na2.net/hubfs/243608892/AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf | 2025-07 |
| S16 | S. Saini, Your Sprint Has Fewer Hours Than You Think (Scrum.org blog, OPINION), https://www.scrum.org/resources/blog/your-sprint-has-fewer-hours-you-think-sprint-capacity-age-ai-agents | 2026-09-30 |
| S17 | S. Saini, How to Run Sprint Review when Half of your Team is AI Agents (Scrum.org blog, OPINION), https://www.scrum.org/resources/blog | 2026-03-30 |
| S18 | Anthropic, Best practices for Claude Code (deterministic vs non-deterministic; fresh reviewer), https://code.claude.com/docs/en/best-practices | read 2026-12-19 |
| S19 | Anthropic, Claude Code Hooks reference (UserPromptSubmit, PreToolUse, PostToolUse, exit 2, onFailure); UserPromptSubmit also fires on /loop and scheduled-task turns, background subagent reports, and messages from other sessions, https://code.claude.com/docs/en/hooks.md | read 2026-12-19 (Claude Code 2.1.353) |
| S20 | Anthropic, Claude Code Permissions and Permission modes, https://code.claude.com/docs/en/permissions.md | read 2026-12-19 |
| S21 | Atlassian Jira Cloud docs: simplified workflow, Configure columns, control chart, https://support.atlassian.com/jira-software-cloud/docs/configure-columns/ | read 2026-12-19 |
| S22 | Atlassian, Configure advanced work item workflows (conditions, validators), https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/ | read 2026-12-19 |
| S23 | Microsoft Learn, Azure Boards: process workflows, state categories, WIP limits, Kanban overview, https://learn.microsoft.com/en-us/azure/devops/boards/ | 2026-11-03 |
| S24 | Microsoft Learn, Azure DevOps branch policies and pipeline approvals and checks, https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops | 2026-11-09 / 2026-12-03 |
| S25 | GitHub Docs: About issue statuses (preview), Projects built-in automations, iteration fields, https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations | 2026-11-23 |
| S26 | GitHub Docs: rulesets, protected branches, code owners, deployment environments, https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets | read 2026-12-19 |
| S27 | GitLab Docs: issue boards (list WIP limits), work item status, iterations, https://docs.gitlab.com/user/project/issue_board/ | 18.4 |
| S28 | GitLab Docs: merge request approval rules, Pipelines must succeed, deployment approvals, https://docs.gitlab.com/ee/user/project/merge_requests/approvals/rules.html | read 2026-12-19 |
| S29 | Linear docs: Cycles, Triage, workflow statuses (statuses via search summary), https://linear.app/docs/use-cycles | undated |
| S30 | Linear docs: GitHub integration, PR and commit automations, https://linear.app/docs/github.md | undated |
| S31 | GitHub Docs: Review Copilot's pull requests (requester approval does not count), https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/review-copilot-prs | read 2026-12-19 |
| S32 | DORA capability: Streamlining change approval, https://dora.dev/capabilities/streamlining-change-approval/ | 2025-10-30 |
| S33 | METR, Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (RCT), https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | 2025-07-10 |
| S34 | Repo facts: plugin-fit.md (read-only survey of maikelsoft-skills at 5cd3600) and shared/refine.md, internal note, not published: processes/_fit/plugin-fit.md | 2026-12-19 |
| S35 | /flow plan: plan-final-v2.md (stages, routes, way of working, release) and plan-v3-grill.md (grills), internal note, not published: round2/plans/plan-final-v2.md | 2026-12-19 |
| S36 | Git project, githooks (pre-receive on the server; local hooks skip with --no-verify), https://git-scm.com/docs/githooks | 2.54.0 |
| S37 | Anthropic, Claude Code GitHub Actions (review on a PR as a CI job, its own credentials), https://code.claude.com/docs/en/github-actions | read 2026-12-19 |
| S38 | Anthropic, Claude Code Tools reference: AskUserQuestion behavior (askUserQuestionTimeout; answers supplied by a PreToolUse hook or a permission host), https://code.claude.com/docs/en/tools-reference.md | read 2026-12-19 |

Not used (UNVERIFIED in the research): bucket-size planning as Ladas's practice, the Atlassian Scrumban page, a fixed AI productivity factor, "Scrumban beats Scrum with agents", "WIP limits fix the review queue" (a hypothesis only), GitHub and Linear native WIP limits, the states of the Azure DevOps Task type.
