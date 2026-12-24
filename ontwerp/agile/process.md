# Standard Agile (process id `agile`)

Date: 2026-12-19. Status: design, revised after validation (`validation.md`). Machine model: `process.json` (`processcheck.py --repo`: 0 errors). Fixes after validation carry `VAL-FIX: <id>`. Fixes after the walk-through test (`test-report.md`) carry `TEST-FIX: <case id>`; an owner default applied to make a case pass carries `DEFAULT (owner may change): <reason>`. `ALIGN: <rule>` marks a change that follows `../common/common.md` (rules A-L). Term changes in the whole file (ALIGN: G7, G8): the old skill "board check" is `work-process:board`; the old skill "iteration" is `work-process:cycle` (modes plan, review, retro); the "recorder" is `decisionlog.py` with the decision log. An item that the autonomous process hands over (ALIGN: handover, K3): a ready item that is not eligible (autonomous T2b) enters Ready for development with no new P3, and a request that autonomous T2 hands over at intake starts in Backlog with its records; P1 and P3 are not asked again when the requester is the PO or the deputy and the spec is unchanged (ALIGN: K4).
Citation rule: each rule has a source id `[Sn]` or `DESIGN: <reason>`. No official guide for "standard Agile" exists: the Agile Alliance calls Agile "a mindset informed by the Agile Manifesto's values and principles", and quotes Cockburn: a methodology is the set of conventions a team agrees to follow [S3] (VAL-FIX: F24). This process is a light composition of the Manifesto [S1][S2], Agile Alliance practices [S4]-[S11], and continuous delivery [S14][S16]. It is the LIGHT default of the work-process plugin (VAL-FIX: M9; DESIGN: owner default for a small team or a solo developer; "simplicity, the art of maximizing the amount of work not done" [S2]).

## Layer 0: the shared front (ALIGN: handover, 2026-12-19)

This process uses the backlog process and the hand-over of the 5 work processes unchanged. The reference is ../common/backlog-process.md (request to ready), ../common/handover.md (the one transition "Ready for development", id handover-ready), and ../common/roles.md (the role catalogue). For Backlog, Refining, Ready, and the transitions B1-B7 and handover-ready, those files and this layer replace the older text of the layers below. The own part of this process starts at the pull.

What changed in this process:
- New state Refining (limit 3). Before, an item was refined in Backlog.
- T1 is now B1 plus handover-ready.
- A returned item (T14) goes to Refining (before: Backlog).
- A feature or an epic waits in Refining, and T22 moves it to In progress when its first child starts.

### 0.1 The shared states and transitions (the same in each process)

| State (id) | Limit in this process |
|---|---|
| Backlog (backlog) | none |
| Refining (refining) | 3 |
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

Older id -> now: T1 -> B1 + handover-ready; T2 -> B3; T3 -> B1 + B4; T18 -> B6; T19 -> B7.

### 0.3 The pull, the way back, and the expedite exception (own transitions)

- The pull: E1 Iteration planning (iteration field), then the pull of a Developer. Who: the PO orders; the Developers select. Commitment point: first In progress. Human stop: P4 batched. Each pull runs readycheck.py again.
- The way back (../common/handover.md section 4): T14, each to Refining, also over its limit; the way into Ready is handover-ready again.
- The expedite exception (../common/handover.md section 5): T20, from Backlog, by the incident owner.

| Id | From -> To | Trigger | Decides | Requires | Check |
|---|---|---|---|---|---|
| T4 | Ready for development -> In progress | A Developer pulls the next item of the current iteration (expedite, fixed date, then rank); an agent may start it for that Developer | dev | item in the current iteration (selected at planning, H4; added later only by the PO's yes at H3, as a found bug with 'PO informed', or as a hotfix) (TEST-FIX: C3, C10); a named Developer as assignee; In progress below the limit; readycheck.py exit 0 again (the item can be days old) [ALIGN: handover] | work-process:move counts In progress against the limit and checks the iteration field; the optional PreToolUse move guard (A11) blocks a tracker write without the move token. Neither stops gh, az, glab, curl, or the web UI |
| T14 | In progress -> Refining | The Developer finds the item too big or the spec wrong and returns it to the PO | dev | reason and open questions; branch and work folder stay; a split child names them in its How line (TEST-FIX: C3); "return <key> <reason>" of the developer (autonomous: the written reason of the run) [ALIGN: handover]; the product part is a question to the PO by po-questions.md [ALIGN: handover]; the branch and the work folder stay; the work-in-progress place is free; the age is not reset [ALIGN: handover]; a return enters Refining also over its limit; no new B1 until Refining is under its limit again [ALIGN: handover] | work-process:move removes spec:ready; a new Ready needs a new PO approval (handover-ready again; ALIGN: handover) |
| T20 | Backlog -> In progress | Production is harmed now: the incident owner accepts the hotfix; it skips Ready and the iteration plan | incident_owner | incident owner decision (H13); at most 1 hotfix in In progress | work-process:move: at most 1 hotfix In progress; it may pass the In progress and the In review limit (TEST-FIX: C5) |
| T22 | Refining -> In progress | The first child item enters In progress (ALIGN: handover: a parent waits in Refining, not in Ready) | agent | a child item is In progress | work-process:move reads the child states; a parent does not count in WIP |

### 0.4 Roles and stops

| Role id of this process | Role of ../common/roles.md |
|---|---|
| po (Product Owner) | product-owner |
| dev (Developer) | software-engineer |
| reviewer (Reviewer) | software-engineer (reviewer hat) |
| release_approver (Release approver) | release-manager |
| incident_owner (Incident owner) | sre (incident owner hat) |
| designer (Designer) | ux-designer |
| tech_lead (Tech lead) | tech-lead |
| team (Team) | all people of the team; the facilitator has the flow-lead hat |
| agent (AI agent) | agent |

The stops P1, P2, and P3 are those of ../common/backlog-process.md section 10 and ../common/handover.md section 7. In the stop table of this file: H1 = P1; H2 = P2; H3 = P3. The count for one small item does not change: P1 and P3 before the pull.

Check: processcheck.py gives 0 errors and 0 warnings on process.json after this alignment. The files before it are process.md.pre-handover.bak and process.json.pre-handover.bak.

## Layer 1: Outline

**Purpose.** A team of 1 to 9 people delivers working software at least once per iteration and keeps main releasable [S2][S14][S16]. Working software is the measure of progress [S2]. Agents prepare, do, and check; a named person makes each decision [S24][S55]. `/flow` does the work on one item (Know, Story, Design, Build, Verify, Release, Learn) [S62]; this process adds only the team level: iteration, board, a simple WIP cap, three events, six metrics.

**Which process (VAL-FIX: M9; ALIGN: the full comparison is `../common/comparison.md`).** The one question that separates them: *do you plan in a fixed iteration, and is a simple cap on started work enough?*

| | Standard Agile (this) | Scrumban | Kanban | AI-assisted Scrum | Autonomous |
|---|---|---|---|---|---|
| Rhythm | fixed iterations: plan, review + retro | planning on a trigger or a cadence, plus continuous pull | no iterations; continuous pull [S12] | Sprints with a Sprint Goal and 5 events [S13] | continuous |
| WIP | 2 caps: In progress ≤ Developers, In review ≤ reviewers [S18] | a limit per column | explicit WIP control per state and policies [S12] | per Scrum team | hard checks |
| Forecast | the team's own forecast; throughput | flow metrics | SLE from history [S12] | Sprint forecast | none |
| People | PO decides; Developers; no Scrum Master | as Agile | no required roles [S12] | PO, SM, Developers [S13] | a person at intake and before production |
| Choose when | most work can be planned a week or two ahead, and the team wants the least process | planned work plus a steady stream of interrupts | mostly unplanned or service work | the team wants the whole Scrum framework | the owner wants no human gate inside the work |

**Do not choose it when:** most work is unplanned (Kanban); a predictable flow with an SLE is needed (Kanban, Scrumban); nobody can be the PO (DESIGN: every process here needs one decider). The evidence for "agile" as a whole is very low [S60]; the evidence is for single practices: small batches [S19], WIP limits [S18], peer review [S20].

**Roles.** Product Owner [S5][S10]. Developers [S10]. Reviewer = a Developer who is not the author [S20]. Release approver [S24][S32]. Incident owner (default: the release approver) [S62]. Designer and tech lead only when needed [S62]. Team (retro; rotating facilitator, DESIGN: XP names a coach as optional [S10]). AI agent: no accountability; the assignee stays a person [S55].

**Cadence.** Iteration of 1 week (1-3 people) or 2 weeks (4-9) (DESIGN inside "usually 1 to 4 weeks" [S4]; the shorter timescale is preferred [S2]). Planning on day 1; an asynchronous daily check; review and retro on the last day [S2][S10]. Refinement continuous [S5]. Release on demand, at least once per iteration [S2][S14].

**Board:** Backlog → Refining → Ready for development → In progress → In review → Merged → Done; Removed. Iteration membership and "blocked" are fields, not columns (VAL-FIX: M9). ALIGN: handover: Refining is new, and the front is the shared one.

```mermaid
flowchart LR
  %% ALIGN: handover: the shared front B1-B7 and handover-ready, then the pull of this process
  BL[Backlog] -->|B1 P1 on record, Refining has room| RF[Refining]
  RF -->|handover-ready PO: ready key| RD[Ready for development]
  RF -.B2 park.-> BL
  RF -.B4 split or remove.-> X([Removed])
  BL -.B3 remove / T21 not an incident.-> X
  RD -.B5 rule changed, gap.-> RF
  RD -.B6 park.-> BL
  RD -.B7 remove.-> X
  BL -->|T20 hotfix: incident owner| P
  RD -->|T4 pull, item of the iteration| P[In progress]
  P -->|T5 blocked flag| P
  P -->|T6 final gate, PR| RV[In review]
  RV -->|T7 changes| P
  RV -->|T8 non-author approves, person merges| M[Merged]
  M -->|T10 Go + green post-deploy check| D([Done])
  M -->|T11 no deploy, rule-bound| D
  M -.T12 failed check: rollback, new linked item.-> M
  P -.T14 too big, spec wrong.-> RF
  P -.T15 PO stops.-> BL
  RV -.T17 PR closed.-> BL
  M -.T13 revert chore.-> X
```

## Layer 2: Mechanics

### 2.1 Events (three team events, plus activities) (VAL-FIX: M9)

| Event | Cadence | Timebox | Outputs → where | Who decides | Preparation | Source |
|---|---|---|---|---|---|---|
| E1 Iteration planning | first working day of each iteration (1 week for 1-3 people, 2 weeks for 4-9) | DESIGN: 30 minutes per iteration week (no source timebox) | selected items in rank order with a one-line How, the team's own forecast ('no data' in iteration 1), review capacity → `docs/iterations/<id>.md`; iteration membership → `iteration field; files: **Iteration:**` | PO: rank; Developers: how much | `work-process:cycle` | [S10][S4] |
| E2 Daily check (asynchronous) | each working day | none: a list; DESIGN: a 15-minute talk only when the list asks for it | deviation list: blocked flags, items older than one week, red CI, failed agent runs, review queue, items that wait for a person; audit of moves and actors (session message) → `tracker board; files: docs/board.md (generated)`; BLOCKED facts posted at once → `comment; files: ## Log` | Developers: the plan for the day; PO: answers | `work-process:board` | [S2][S12] |
| E3 Refinement (continuous) | continuous; top of the rank | none; at most 3 question rounds (cycle.md) | spec:ready and Approved: link after the PO's own yes → `label spec:ready; files: **Status:**`; questions and answers → `comment; files: ## Log`; size call → `label or field size; files: **Size:**`; rank set or changed by the PO (VAL-FIX: M7) → `tracker rank; files: docs/backlog/order.md` | PO: text and Ready; Developers: size call | `product-flow:refine` | [S5][S7] |
| E4 Iteration review and retrospective (one session, two parts) | last working day of the iteration | DESIGN: 45 minutes per iteration week in total | Review: done and released items, carried-over items, 6 core metrics, PO outcome line → `docs/iterations/<id>.md`; feedback as new items with a source: link → `tracker item; files: docs/backlog/<key>.md`; 1 to 3 actions as chore items → `tracker item`; process change by PR (CODEOWNERS) → `.claude/process.json; ## Process in .claude/rules/delivery.md` | PO: outcome and new items; Team: actions | `work-process:cycle` | [S2][S61][S65] |
| E5 Intake | when a request arrives | none | request, route, Grill 1 decisions → `docs/flow/<slug>.md`; answers to an open stop only (SOFT audit) → `.work-process/decisions.jsonl (git-ignored)` | PO: grill answers; the push is approved at H3 | `delivery-flow:flow` | [S62][S63] |
| E6 Release | on demand; at least once per iteration | none | release record with Go: and the post-deploy result → `docs/releases/<version-or-date>.md`; RESULTS after one yes per release → `comment; files: ## Log` | Release approver: Go | `delivery-flow:prepare-release` | [S2][S14][S16] |
| E7 Learn (after release; never holds Done) | after a release with a measure, and after each hotfix | none | ## Learn line: measure read, postmortem link → `docs/flow/<slug>.md`; chosen findings as items with a source: link → `tracker item; files: docs/backlog/<key>.md` | PO (incident owner for a postmortem): which finding becomes an item | `delivery-flow:operate` | [S62] |
| E8 Design approval (inside In progress, before the plan gate) | per item with UI work or an architecture signal | none; at most 2 change rounds | Approved: in ux-design.md; Accepted: in arch.md → `docs/work/<item>/ux-design.md, arch.md` | Designer; tech lead | `ux-design:ux-design` | [S62] |

- E1: the team gives its own forecast; from iteration 4 on the agent shows the throughput of the last 3 iterations next to it (DESIGN; VAL-FIX: B1, F22). Velocity "is not itself a budget or a forecast" [S8]; it is off by default (DESIGN: the plugins fill no estimate today [S64]) (VAL-FIX: F20). The detailed plan of an item is made at the pull (Grill 2, plan gate) [S63].
- E2: a list, not a meeting (DESIGN: principle 4 asks for daily work together [S2]; principle 6 prefers face-to-face talk [S2], so the list asks for a short talk when an item waits for a person or is blocked; VAL-FIX: validation §1).
- E4: review on working software with the PO [S2], then the retro; it ends with 1 to 3 actions written as chore items (DESIGN after [S65], an opinion; principle 12 [S2]). Release is on demand before it, so it is no release gate [S14]. Feedback is a new item with a `source:` link, never a reopen [S62].
- Sustainable pace (principle 8 [S2]): the WIP caps of 2.3 and carried-over items at E4 are the signal (DESIGN).

### 2.2 States (team of 3 Developers, 2 reviewers)

| State | Category | WIP | Entry policy | Exit policy | Owner |
|---|---|---|---|---|---|
| Backlog | backlog | none | A new request: a flow file with "**Board:** backlog", or a tracker item that a person made (spec:draft) [ALIGN: handover]; A parked item (B2, B6), or an item that a rule of the process sends back; It is an option: no commitment, and the PO can remove it at no cost [BP2] | B1 to Refining: P1 on record, Refining below its limit, Ready below its maximum; B3 to Removed: only the PO, with a reason; A hotfix leaves by the expedite transition of the process (handover.md section 5) | PO |
| Refining | backlog | 3 | B1 from Backlog; B5 from Ready; the way back from development (handover.md section 4), also over the limit [ALIGN: handover]; The flow file has the route line and the Grill 1 answers or the skip line | handover-ready to Ready: the contract of handover.md section 2 (readycheck.py exit 0) and the "ready <key>" of the PO; B2 to Backlog (park, or 3 refine rounds with open questions); B4 to Removed (split or remove); A feature or an epic leaves by the parent transition of the process | PO |
| Ready for development | ready | none on entry | The first time only by the transition handover-ready [ALIGN: handover]; Back from the pull state of the process when nobody started the item (the reverse of the pull, for example the end of a Sprint): no new approval, and readycheck.py runs again at the next pull; The contract of handover.md section 2 is true; nobody started; the process has not pulled the item yet | The pull of the process (handover.md section 6); readycheck.py runs again at the pull; B5 to Refining (a rule changes, a gap, or a stale record); B6 to Backlog (park); B7 to Removed | PO |
| In progress | in_progress | 3 | A named Developer is the assignee; agent marker when an agent works; In progress count is below the limit (expedite excepted); run.md header in docs/work/<item>/ | In review: final gate passed and the PR is open (T6); Blocked flag set or cleared without a move (T5); Refining: too big or spec wrong (T14; ALIGN: handover); Backlog: the PO stops it (T15); Hotfix: Removed by the incident owner, mitigated by rollback or not an incident (T16); Parent: Done when each child is Done or Removed and the PO confirms (T23) | Developer |
| In review | review | 2 | A PR exists, linked with Refs (not a closing keyword); workcheck.py --final and speclock.py check 0 errors (story, bug, hotfix); review.md 0 open blocking findings; In review count below the limit | Merged: a non-author approves, required checks green, a person merges (T8); solo: T9; In progress on requested changes or red CI (T7); Backlog when the PR is closed without a merge (T17) | Reviewer |
| Merged (ready to release) | in_progress | - | The PR is merged to main; the release note is under Unreleased | Done: Go by the release approver, deploy, green post-deploy check (T10); or no deploy, only under the rule of T11; Failed post-deploy check: rollback, a linked follow-up item, the next Go covers both (T12); Removed: the PO decides not to release; a linked revert chore goes through T6-T10 (T13) | Release approver |
| Done (in production) | done | - | Each Definition of Done item is true; The release record names the item (VAL-FIX: F11); RESULTS is posted or 'skipped by <name>' | None. A later problem or a review finding is a new item with a source: link | Release approver |
| Removed | removed | - | Declined, removed, split, or stopped by the PO (hotfix: the incident owner); the reason is in a comment | None. A new request starts in Backlog (ALIGN: handover) | Product Owner |

Ready is the team's Definition of Ready, "generally based on" INVEST [S7][S11], checked per type: story, bug, feature, epic = Behaviour spec checks [S64]; chore = `## Checks` table; spike = question, time box, decision (DESIGN: chores and spikes have no Behaviour spec, so no specsync or speclock [S64]). A spike writes its answer to `docs/work/<item>/spike.md` (Question, Time box, Findings, Decision line), and an ADR in `docs/decisions/` with `dev-docs:doc-adr` when the decision is architectural; that file is what the PR merges and what T11 case (c) reads (TEST-FIX: C7). Only refine sets spec:ready, after "Is this item ready to build?" in its own message [S64]. Merged and Done are separate because "batches of work aren't complete until they're deployed to production" [S19] (VAL-FIX: F21).

### 2.3 WIP caps and item size (VAL-FIX: B1)

1. In progress ≤ number of Developers (3), from capacity only: "if you have four pairs of developers, don't allow more than four cards" [S18]. A blocked item keeps its place and counts (DESIGN: a block gets attention). A hotfix may pass it (max 1). A second incident while a hotfix is In progress: the incident owner mitigates by rollback (T16 route) or the second hotfix waits until the first is merged; the max of 1 stays, and a start at once needs the typed `expedite <key> over <first key>` of the incident owner, a breach that E4 lists (ALIGN: L3; TEST-FIX: C10; DEFAULT (owner may change): the safest choice, one expedite lane [S67]).
2. In review ≤ number of reviewers (2); solo mode (no human reviewer): In review ≤ 1, the agent-review job is the one review place (TEST-FIX: C8; DEFAULT (owner may change): a cap of 0 would refuse every T6) (DESIGN: limit agent output to human review capacity; vendor data shows PR review time up 91% in high-AI teams [S22]) (VAL-FIX: M10).
3. A cap applies only to a new start (T4, T6, T20); a return (T7) is never refused. When In review is full, the item waits In progress with the blocked flag `review room`. T6 for the same PR after a T7 is a return to review, not a new start: it is never refused, and In review may pass its cap by that item until the next merge; work-process:board lists it (TEST-FIX: C4). A hotfix (max 1) may pass the In review cap too (TEST-FIX: C5; the expedite lane passes the WIP limits [S67]).
4. Do not raise a cap when people are idle; lower it when it is easy to meet [S18]. Tracker limits are warnings only [S38][S44]; the count is in `work-process:move`.
5. **Size, best guess:** an item fits one week: "Any batch of code that takes longer than a week to complete and check is too big" [S19]. This is a labelled BEST GUESS with no probability [S12]. No SLE until data exists; the SLE (85th percentile of the last 20 finished items, DESIGN minimum) is offered in 2.10. Little's Law holds only for long-run averages of a stable system [S23], so it is used only as an offered measurement check at E4, never to set a cap or a size.

### 2.4 Priority rules

Expedite = hotfix (A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item (D12). Intake: a user report, taken in by the service desk or another person.): the incident owner accepts (T20), at most 1 in progress, it may pass the cap, the merge (H11) and Go (H12) stay HARD [S62][S67]. Fixed date: the PO sets the due date and ranks it [S67]. All other items: PO rank [S5]. At least 1 chore per iteration (DESIGN: "continuous attention to technical excellence" [S2]). Pull order: hotfix, fixed date due in the iteration, then rank (DESIGN).

**Add an item during the iteration (TEST-FIX: C3, C10).** An item enters the current iteration after planning only (a) with the PO's yes to `add <key> to iteration <id>?`, asked after the hand-over in a message of its own or in the daily batch (ALIGN: handover: the hand-over H3 holds no iteration), or (b) as a bug found during the work (2.9, `PO informed`), or (c) as a hotfix (T20). `work-process:move` writes `Added: <key> by <name>` to `docs/iterations/<id>.md`. No extra stop: the question rides on H3 (DESIGN). **Urgent work that is not an incident:** the PO adds it by (a) with a due date (class fixed date); it takes the next free In progress place; to make room at once, the PO stops a started item (T15, H16). The cap is never raised for it [S18]. More classes of service are a Kanban practice and are not part of this process (VAL-FIX: M9).

### 2.5 Definition of Done (default; changed by PR to `## Process`) [S6]

1. Ready check passed; story, bug, hotfix: each rule has a locked test that passes [S64]. 2. Build, tests, and lint green as required CI checks [S16][S29]. 3. `review.md` 0 open blocking findings; security review when `riskcheck.py` raises it [S64]. 4. `docscheck.py` 0 findings; a release note under Unreleased [S62][S64]. 5. PR approved by a non-author (solo: the agent-review check) [S20][S57]. 6. In production with a green post-deploy check, or no deploy under the rule of T11 [S19][S62]. 7. Agent work is marked; a person is the assignee [S55]. Work that misses the DoD does not count as done [S6].

### 2.6 Proof of a human decision (checked against research-A and the hooks reference copy)

The agent never writes `Approved:`, `Accepted:`, or `Go:` from its own words; it copies a line from one of these records, with the link (DESIGN).

| Source | Verified? | Verdict | Why |
|---|---|---|---|
| (a) UserPromptSubmit hook records the text that the person typed | yes: the hook gets the `prompt` field from the harness [S25] | **SOFT** | The hooks reference says the hook "don't fire only on prompts you type": also on a scheduled task or `/loop` iteration, a background subagent reporting back, and a message another session sends [S25] (VAL-FIX: F23); the input has no origin field; the log file is in reach of the agent's Bash. Use: audit. decisionlog.py stores only a prompt that answers an open stop (the skill writes a pending-stop marker first), at most 500 characters, git-ignored (VAL-FIX: F17) |
| (b) PR approval by a user other than the author, server side | yes for GitLab: creator approval is prevented by default, committers approval is an option [S33]; GitHub: required approvals and checks [S29][S30], and a requester's approval of a Copilot PR "won't count" [S57]; Azure DevOps: minimum reviewers [S35] | **HARD** on GitLab; GitHub and Azure DevOps: **HARD after the setup test** (a dry-run PR where the author tries to approve), **SOFT until then** (VAL-FIX: F25) | the rule runs on the server, outside the agent; needs the agent to push under the Developer's identity and to have no merge right [S26] |
| (c) Tracker transition or comment by the person's account | partly: Jira conditions (Permission, Only Assignee, Separation of Duties) can limit a transition to a group [S37]; GitHub Projects and Linear only automate moves [S46][S56]; the Azure DevOps custom rules page names no block of a state change [S45] | **HARD on Jira only when the person makes the move** with their own account under a condition; **SOFT elsewhere**, and SOFT on Jira when the agent moves (VAL-FIX: M1) | the history shows an actor, but the agent may hold the person's token; setup asks for a separate agent account (A12); with it, and with actorcheck.py, the actor record is HARD proof of who wrote (ALIGN: A3) |
| (d) AskUserQuestion answer | yes [S27] | **SOFT** | with `askUserQuestionTimeout`, an open question closes and "Claude proceeds on its own judgment" [S27]; a PreToolUse hook can change the tool input [S25]; a subagent cannot ask [S28] |
| (e) Environment approval for production | yes [S32][S34][S36] | **HARD** | required reviewers and Prevent self-review [S32]; the GitLab trigger user cannot approve by default [S34]; Azure DevOps approvals and checks [S36] |

Default (VAL-FIX: M1): the agent makes the Ready move after the PO's own message, so H3 is SOFT on every tracker. Offered for Jira (A13): the PO makes the Ready transition with the PO's own account under a PO-group condition, the refine skill stops after the label, and H3 is HARD. HARD stops in this process: H11 (merge) and H12 (Go), plus H4, H14, H15 through PR merges.

**Solo developer (DESIGN, Q1; ALIGN: E1-E6, the common solo path with Release mode prepare).** T9 replaces H11 by a required CI check: a fresh agent that did not write the code reviews the PR, and the merge needs it green [S29]; the person merges. The human check is the Go (H12). On GitHub, Prevent self-review would likely stop one person from approving a deploy that the same person started (inference from [S32], tested at setup), so solo mode leaves it off. Claude Code docs keep "approving the merge at the end" with the person [S24].

### 2.7 Human stops (VAL-FIX: M5)

| Stop | Step | Person | Sees | Decides | Proof | Applies |
|---|---|---|---|---|---|---|
| H1 (P1) | E5 | Product Owner | route line + Grill 1 round 1 (at most 5 questions, each with a recommended answer); full depth (feature, epic): the G1 line 'Is this the goal?' | `ok` \| answers \| `skip` \| `stop` | typed text, UserPromptSubmit hook decisionlog.py: **SOFT** | each item when Grill 1 is on (not hotfix); replaces a separate intake accept (VAL-FIX: M5) |
| H2 (P2) | E3, in Refining (ALIGN: handover) | Product Owner | one message with the open questions of refine (and Grill 1 round 2 gaps) | answers \| ok | typed text: **SOFT** | only with a gap |
| H3 (P3) | handover-ready, B4 at a split (ALIGN: handover) | Product Owner | in a message of its own: the exact item text or the changes; the readycheck.py result; the signals (UI work, architecture); the push summary of a new item (the size call is input to E1, not to the hand-over) | `ready <key>` (and push) \| `change` \| `split` \| `park` \| `remove <key> <reason>` | typed text in its own message; Jira option: the PO's own transition under a PO-group condition: **SOFT; HARD with the Jira option** | each story, bug, chore, and spike |
| H4 (P4) | E1 | Product Owner | candidates in rank with size call and How line; review capacity; carried-over items; the team's forecast | `commit <keys>`: rank (PO) and selection (Developers) | iteration record merged by a PR that another person approves: **HARD with branch protection; SOFT in solo mode** | once per iteration |
| H5 (P6) | E8 | Designer | mockups of each state, design spec | `design <key>` (Approved) \| `change` (at most 2 rounds) | typed text; ux-design.md is in the PR (H11): **SOFT, covered by H11** | UI work only |
| H6 (P7) | E8 | Tech lead | arch.md options and ADR draft | `design <key>` (Accepted) \| `change` | typed text; arch.md is in the PR (H11): **SOFT, covered by H11** | architecture signal only |
| H7 (P5) | T4 | Developer | Grill 2 (at most 3 questions) with the scenario list (small); plan.md summary (medium, large); runs after H5 and H6 | `ok` \| `change` \| `return` (T14) | typed text: **SOFT** | small, medium, large; not patch, not spike; team mode: G1 of deliver-story |
| H8 (P8) | T4 | Developer | the locked test file and scenarios of one high-risk rule (build references/spec.md:55) | 'Does this test say what rule R<n> means?' yes \| change | typed text: **SOFT** | high-risk rules only (exists today) |
| H9 (P2 in the build) | T4, T7 | Product Owner | a product question or a spec change found during the build or in a PR comment (po-questions.md; build SKILL.md:58) | answer \| accept the change (the item may go back by T14) | PO's typed answer or the PO's tracker comment: **SOFT** | only when it arises (exists today) |
| H10 (P9) | T6 | Developer | final report (at most 250 words): tests, checks, review result, risk, undo | `pr <key>` \| `change` \| `return` (T14) | typed text: **SOFT, followed by H11** | mode 'Final gate: ask' (plan default); none in mode 'pr' (Q4); team mode: G2 |
| H11 (P10) | T7, T8 | Reviewer | PR diff; Testing, Risk, How to undo; CI; review.md | approve \| request changes \| close | PR approval by a non-author, enforced by the git host: **HARD on GitLab; HARD on GitHub and Azure DevOps after the setup test, SOFT until then** | every item; solo mode: the agent-review check instead |
| H12 (P11) | T10, T11, T12, E6 | Release approver | release record: scope with keys, notes, rollback steps, post-deploy check; for T11 the no-deploy reason | `go` \| `no-go` \| `rollback <key> [revert]` | environment approval in the CI system: **HARD with a pipeline; SOFT in mode prepare** | once per release; once per hotfix |
| H13 (P12) | T16, T20, T21 | Incident owner | incident facts, last deploy diff, rollback option | `expedite <key>` (fix forward) \| `rollback` \| `route fix` (not an incident) \| `remove` | typed text; H11 and H12 stay HARD: **SOFT** | hotfix only |
| H14 (P13) | E4, T23 | Product Owner | done and released items, carried-over items, 6 core metrics, feedback drafts, parents with no open child | outcome line \| new items (never a reopen) \| close a parent | iteration record merged by PR: **HARD with branch protection; SOFT in solo mode** | once per iteration |
| H15 (P13) | E4 | Team | data pack: cycle time, carried-over, rework rounds, rollbacks, escaped bugs | 1 to 3 actions \| a process change | process change merged by PR with CODEOWNERS: **HARD with CODEOWNERS** | once per iteration |
| H16 (P14) | B2, B3, B6, B7, T13, T15, T17 | Product Owner | item, reason, work done so far | `park` \| `remove <key> <reason>` | typed text; work-process:board lists the actor: **SOFT** | on demand |
| H17 (P15) | E7 | Product Owner | Learn findings with the measure read | which findings become items | typed text: **SOFT** | after a release with a measure; incident owner for a postmortem |
| H18 (P11 posts) | E6, T10 | Release approver | the RESULTS drafts of the release | `yes` (post) \| `change` \| `no` (by name) | typed text: **SOFT** | 'Tracker posts: ask': once per release |

If the person does not answer, nothing moves. A run without a person stops at the next stop, writes the evidence package to `run.md`, and E2 lists the item under "waits for a person"; a timed-out question is no answer [S27] (DESIGN).

**Unattended run and the answer sheet (TEST-FIX: C11; ALIGN: A8, A9).** `dev-flow:build` lets an answer sheet that the prompt names count as the answer of the human, and lets the sheet approve the plan gate and the lock (build SKILL.md:77, references/spec.md:80). In this process an answer sheet counts only for H7 (and the lock of rules that are not high risk, which H7 approves), and only when the named Developer committed it before the run (git author = that Developer; the sheet names the item key). H8 (high-risk lock), H9, H10, and every PO, reviewer, and release stop are never answered by a sheet: the run stops there. Technical answers marked "assumed" by build are listed in the H10 report. In mode `pr` (Q4) the agent may open the PR at night (T6 checks run); the review waits for the reviewer.

**PO absent (ALIGN: A10; TEST-FIX: C9; DEFAULT (owner may change): the sources name one PO [S5] and give no rule for absence; a named deputy keeps the flow without a decision by an agent).** Setup (A1) names a PO deputy. When the PO marks an absence (a line `PO absent: <from>-<to>; deputy: <name>` in `## Process`), the deputy answers each PO stop (H2, H3, H4, H9, H14, H16, H17); each record reads `<deputy> for PO`. Without a deputy, PO stops wait; E1 runs with the rank unchanged and the Developers select from the Ready items in that rank, record line `PO absent: rank unchanged`; H14 waits for the PO's return and the iteration record merges with the outcome line `pending PO`.

Counts per item (ALIGN: J1-J4: common ids in the first column, the words of common.md H; from this table; H4, H14, H15 per iteration and H12, H18 per release are batched; H8 and H9 only when they arise):

| Route | Mode "Final gate: ask" (plan default) | Mode "pr" (Q4) | HARD |
|---|---|---|---|
| Small story | H1, H3, H7, H10, H11 = 5 (+H2 with a gap, +H5 with UI) | 4 | H11 |
| Medium story | H1, H2?, H3, H5?, H6?, H7, H10, H11 = 5 to 8 | 4 to 7 | H11 |
| Bug or chore | H1, H3, H7 (not patch), H10, H11 = 4 to 5 | 3 to 4 | H11 |
| Spike | H1, H3, H10, H11 = 4 (no Grill 2 [S63]) | 3 | H11 |
| Hotfix | H13, H10, H11, H12 = 4 | 3 | H11, H12 |
| Solo small story | H1, H3, H7, H10 = 4; H12 per release | 3 | H12 |

The separate intake accept is gone: the push needs the PO's yes anyway (backlog-push never creates an item without a person [S64]), so it rides on H3, and H1 is only the grill message (VAL-FIX: M5; the plan confirms the route only for hotfix, epic, new product, or a tie [S62]). Today a medium story has about 8 to 9 stops [S64].

### 2.8 One item and the `/flow` stages [S62][S63] (VAL-FIX: M6)

Intake and Grill 1 in Backlog (E5, H1, then B1) → Know and Story in Refining → refine, the push, and the hand-over into Ready for development (H2, H3, handover-ready; ALIGN: handover) → selection at E1 → In progress: Design first (E8: H5, H6), then Grill 2 and the plan gate (H7), then Build (H8, H9 when they arise). This is the plan order ux, design, plan [S62]; a design change after the plan gate reopens the plan gate (DESIGN). In review: Verify, PR, CI, H11. Merged: the release note is in the PR branch [S62]. Done: stage Release (E6, H12, H18). Learn (E7, H17) runs after Done and never holds it. When `## Process` names a process, `delivery-flow:flow` and `update-item` call `work-process:move` for every status write, and the state names come from `.claude/process.json`, not from the two facts of `## Tracker` (DESIGN: one status writer).

### 2.9 Iteration end, stop, and a failed post-deploy check

- Not started items stay Ready; their iteration field is cleared; the next planning ranks them again (DESIGN [S9]). `work-process:cycle` clears the field before it closes the iteration in the tracker on every tracker, not only Linear: a tracker close (Jira complete sprint, a Linear cycle) moves the open items as one group (TEST-FIX: C13; the Linear roll-over [S52] applied to all trackers).
- Started items (In progress, In review, Merged) carry over with `Carried over: <key>`; they count in the iteration in which they reach Done [S6]; DEFAULT (owner may change): carry over, the recommended answer of Q2 (TEST-FIX: C13). DESIGN departure from "work should stop at the end of the timebox" [S9]: items are a week or less, and a stop throws away done work; `carried_over` shows it at E4 (Q2).
- No iteration cancel (DESIGN: no source defines one outside Scrum [S13]); the PO stops single items (T15, T17).
- Failed post-deploy check (ALIGN: D1-D6; this process had the rule already): a person or the pipeline rolls back; the item stays Merged with the flag `rolled back`; a new linked item fixes the cause; the next Go covers both (T12) [S62]; `rollback <key> revert` gives the revert chore and Removed (T13). After a rollback, main holds the failing change, so main is not releasable until the fix is merged (TEST-FIX: C6). The follow-up item is drafted by `product-flow:bug-item`, gets class fixed date (due: the next release), and is added to the current iteration by the PO's yes on its H3 (add rule of 2.4). `prepare-release` refuses a Go while a T12 item has no merged follow-up. When the fix is not merged within 2 working days, work-process:board asks the PO to choose: wait, or a revert chore (T13) (DEFAULT (owner may change): 2 working days; the safest choice that keeps main releasable [S14][S16]). After Done, a problem is a new linked item, never a reopen [S62].
- A revert is a chore item with a link, with its own review and Go (T13) (VAL-FIX: M4).
- Return to Refining (T14; ALIGN: handover, also over the Refining limit) or a PO stop to Backlog (T15, T17): the branch and the work folder stay; a split child that continues the work names the parent branch and folder in its How line (TEST-FIX: C3).
- A bug found during the work: one question, "in this run or a new item?" [S62]; recommended: in this run when it breaks a rule of the item; else a new item that the Developer adds to the iteration with `PO informed` in the record (DESIGN).
- **Git (round 3, 2026-12-20; ALIGN: D10).** The full rule table, with the owner decisions D4-D8 and source GIT, is in [git.md](git.md). In short: one branch `<type>/<key>-<slug>` for each item from an up-to-date main, an own worktree with its own port and test database for each agent or parallel item (D7), squash merge by a person (D4), main merged into an open pull request and never a force push by the agent (D5), and a tag at the Go. A hotfix (T20) is fixed on main by a normal pull request; when Merged holds items without a Go, the fix is then cherry-picked with `-x` onto `release/<production tag>` and released from there (D6). A bug goes through Ready as a bug item and is fixed on `fix/<key>-<slug>` with the test of the broken rule first; a bug found in the work is "in this run" (a commit on the same branch) or a new item (common L2).

### 2.10 Metrics (6 core, the rest offered) (VAL-FIX: F26)

| Metric | Definition | Default | Computed by | Source |
|---|---|---|---|---|
| Throughput | Number of flow items (story, bug, chore, spike, hotfix) that reached Done per iteration (a count, no size) | on | script | [S12] |
| Cycle time | Elapsed time from the first move to In progress to the move to Done | on | script | [S12] |
| Work item age | Elapsed time from the first move to In progress to now, for items not yet Done; the daily check names items older than one week | on | script | [S12] |
| Carried-over items | Number of started items at the iteration end that move to the next iteration | on | script | [S9] |
| Deployment frequency | Number of deployments to production per iteration | on | script | [S15] |
| Change fail rate | Share of deployments that need immediate intervention (rollback or hotfix) | on | script | [S15] |
| Service level expectation (offered) | Elapsed time with a probability from observed cycle times: the 85th percentile of the last 20 finished items (DESIGN minimum); before that, no probability | offered | script | [S12] |
| Little's Law check (offered) | For one finished iteration: average WIP compared with average throughput x average cycle time; a large gap means the system was not stable (a question at E4, never a gate) | offered | script | [S23] |
| Review wait (offered) | Elapsed time an item stays In review | offered | script | [S22] |
| Failed deployment recovery time (offered) | Time from a failed post-deploy check to a green check again, from release record times | offered | script | [S15] |
| Velocity (offered, off) | Sum of the estimates of the finished stories of an iteration; not a budget or a forecast; team-local | offered | tracker | [S8] |

Data: the status history through the tracker API where setup confirms the call; else the `## History` lines of `work-process:move`. A UI move shows only in the tracker history. Metrics come from timestamps, never from self-report: in one RCT developers believed in a 20% speed-up after a 19% slowdown [S58]. Change lead time and deployment rework rate are left out: the tracker history does not hold commit-to-production data (VAL-FIX: F26).

## Layer 3: Detail

### 3.1 Transitions (23, was 29; VAL-FIX: M9)

Moves go through `work-process:move` (DESIGN: a skill step is context, a check in a script or on the server is enforced [S25]). Column "Check" gives the mechanism, the strength, and `blocks`: true only when a script, hook, or server rule can refuse the move; a person-decided row with only a typed-text record has `blocks: false` (VAL-FIX: M2).

| Id | From | To | Item types | Trigger | Who moves | Writes → where | Check | Stop | Source |
|---|---|---|---|---|---|---|---|---|---|
| B1 | Backlog | Refining | all | Start of refinement: the PO confirmed the route with Grill 1 round 1 (P1), and the item is on top of the PO order or the PO named it (ALIGN: handover) | PO; the agent may do the move | state Refining; route line, Grill 1 answers or "grill-goal: skipped by <name> (<date>)" | movecheck.py --to refining: the decision reference of P1, the Refining count against its limit, the Ready count against its maximum | P1 | ../common/backlog-process.md section 7 |
| B2 | Refining | Backlog | all | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions (ALIGN: handover) | PO; the agent may do the move | state Backlog; reason and the open questions | none | P1 or P3 option park | ../common/backlog-process.md section 7 |
| B3 | Backlog | Removed | all | The PO declines or removes the item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) | P1 option remove; P14 | ../common/backlog-process.md section 7 |
| B4 | Refining | Removed | all | The item is too big and the PO approves the split ("split <key>"), or the PO removes it ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed (resolution split, or the reason); reason and the child keys | backlogtree.py: each child exists with its link before the parent closes; movecheck.py --to removed: the decision reference of the PO | P3 option split or remove | ../common/backlog-process.md section 7 |
| handover-ready | Refining | Ready for development | story, bug, chore, spike | The PO answers "ready <key>" to the question "Is this item ready to build?" (ALIGN: handover) | PO; the agent may do the move | spec:ready (by the refine pass); the item, created by backlog-push when it is new; "Approved: <name> (<role>, <date>, <proof reference>)" and the comment "Ready for development" with the spec fingerprint, the signals, and the links; state Ready; decision "ready <key>" with its proof reference. Requires: the contract H1-H8 of ../common/handover.md section 2 | readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process | P3 | ../common/backlog-process.md section 7 |
| B5 | Ready for development | Refining | all | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process (ALIGN: handover) | PO; the agent may do the move | state Refining; spec:draft when a rule changes; reason | movecheck.py --to refining; specsync.py diff names the changed rules; a return may pass the Refining limit | - | ../common/backlog-process.md section 7 |
| B6 | Ready for development | Backlog | all | The PO parks a ready item ("park <key>") (ALIGN: handover) | PO; the agent may do the move | state Backlog; spec:draft; reason | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready | P14 | ../common/backlog-process.md section 7 |
| B7 | Ready for development | Removed | all | The PO removes a ready item ("remove <key> <reason>") (ALIGN: handover) | PO; the agent may do the move | state Removed with the resolution; reason | movecheck.py --to removed: the decision reference of the PO with a reason; proof by the strongest source of the project (common.md A1-A3, A7) | P14 | ../common/backlog-process.md section 7 |
| T4 | Ready for development | In progress (ALIGN: handover: the pull) | story, bug, chore, spike | A Developer pulls the next item of the current iteration (expedite, fixed date, then rank); an agent may start it for that Developer | Developer; agent yes: for the named Developer, below the WIP limit | assignee and agent marker → `assignee; files: **Agent:**`; status In progress → `Status / State / Project Status; files: **Board:**`; run.md header → `docs/work/<item>/` | work-process:move counts In progress against the limit and checks the iteration field; the optional PreToolUse move guard (A11) blocks a tracker write without the move token. Neither stops gh, az, glab, curl, or the web UI (**script**, HARD, blocks: true) | - | [S18][S4] VAL-FIX: M9 |
| T5 | In progress | In progress | story, bug, chore, spike, hotfix | The work waits on something outside the team (or the wait ends): set or clear the blocked flag; the item keeps its WIP place | Developer; agent yes: facts, not a decision: posted at once (VAL-FIX: M5) | Blocked: <what>; owner; since <date> (or Unblocked <date>) → `comment; files: ## Log`; flag set or cleared → `label blocked; files: **Blocked:**` | none (DESIGN: no decision to protect) | - | [S12] VAL-FIX: M9, F12 |
| T6 | In progress | In review | story, bug, chore, spike, hotfix | Final gate: the scripts pass and the Developer says yes to open the PR (setting 'Final gate: ask'); with 'Final gate: pr' the agent opens the PR when the scripts pass | Developer; agent yes: opens the PR after the yes, or at once in mode pr | PR opened, linked with Refs → `git host PR`; status In review → `Status / State / Project Status; files: **Board:**`; 0 open blocking findings → `docs/work/<item>/review.md`; entry under Unreleased in the PR branch → `CHANGELOG.md` | per type: story, bug, hotfix = workcheck.py --final and speclock.py check; chore = ## Checks results; spike = a fresh reviewer checked the answer; review.md 0 open blocking findings; In review count (**script**, HARD, blocks: true) | H10 (mode ask) | [S62][S64][S22] VAL-FIX: M5 |
| T7 | In review | In progress | story, bug, chore, spike, hotfix | Changes requested, CI red, or a blocking comment | Reviewer; agent yes: when the tool shows it | status In progress → `Status / State / Project Status; files: **Board:**`; review round n → `docs/work/<item>/review.md` | round counter of cycle.md: at the cap the agent stops and the Developer decides; a return is never refused by a WIP limit (**script**, HARD, blocks: true) | H11 | [S64] |
| T8 | In review | Merged (ready to release) | story, bug, chore, spike, hotfix | A reviewer who is not the author approves; required checks are green; a person merges | Reviewer; agent no | merge commit → `git host PR`; status Merged → `Status / State / Project Status; files: **Board:**`; Verify line: PR link, merged → `docs/flow/<slug>.md` | server rule: Require a pull request before merging with required approvals and required checks (GitHub ruleset or branch protection); GitLab: prevent creator approval (default on) and committers approval; Azure DevOps: minimum reviewers; deny rule on gh pr merge for the agent (**person**, HARD on GitLab; HARD on GitHub and Azure DevOps after the setup test (Q5), SOFT until then, blocks: true) | H11 | [S20][S29][S30][S33][S35] VAL-FIX: F25 |
| T9 | In review | Merged (ready to release) | story, bug, chore, spike, hotfix | Solo mode (one Developer): required checks and the fresh-agent review job are green; the person merges the own PR | Developer; agent no | merge commit → `git host PR`; status Merged → `Status / State / Project Status; files: **Board:**`; Verify line: solo, agent-review job link → `docs/flow/<slug>.md` | required status checks before merge: tests and the agent-review job (a fresh agent that did not write the code) (**ci**, HARD for the checks; no human second look: the Go (H12) is the human check, blocks: true) | H12 later | [S29][S24] |
| T10 | Merged (ready to release) | Done (in production) | story, bug, chore, hotfix | The release approver gives Go; the pipeline deploys; the post-deploy check is green | Release approver; agent no | Go: <name> (<date>), scope, post-deploy result → `docs/releases/<version-or-date>.md`; status Done → `Status / State / Project Status; files: **Board:**`; RESULTS, or 'skipped by <name>' → `comment; files: ## Log`; Release line → `docs/flow/<slug>.md` | environment protection: required reviewer = release approver (GitHub, Prevent self-review off in solo mode); GitLab deployment approvals; Azure DevOps approvals and checks; post-deploy check job (**ci**, HARD with a pipeline; SOFT in mode prepare without one, blocks: true) | H12, H18 | [S14][S19][S32][S34][S36] VAL-FIX: F11 |
| T11 | Merged (ready to release) | Done (in production) | story, bug, chore, spike | No deploy: (a) the project has 'Release: none', (b) pathcheck.py shows that the diff touches only the docs paths of ## Process, or (c) a spike with its decision line; with a pipeline, cases (b) and (c) need the release approver's yes on the reason | Release approver; agent yes: only case (a) without a person; (b) and (c) after the release approver's yes | status Done → `Status / State / Project Status; files: **Board:**`; Release: - with the case and reason → `docs/flow/<slug>.md`; RESULTS → `comment; files: ## Log` | pathcheck.py (new): the merged diff touches only the listed docs paths; flowstate.py check --final: the Release line names the case (**script**, HARD for (a) and (b); the yes for (b) and (c) is SOFT, blocks: true) | H12 (cases b and c with a pipeline) | [S62] VAL-FIX: M3 |
| T12 | Merged (ready to release) | Merged (ready to release) | story, bug, chore, hotfix | The post-deploy check failed: a person or the pipeline rolls back; a new linked item fixes the cause; the next Go covers both | Release approver; agent no | rolled back <time>, reason → `docs/releases/<version-or-date>.md`; ROLLBACK with the follow-up key → `comment; files: ## Log`; new item with source: link → `tracker item; files: docs/backlog/<key>.md` | the agent has no production credentials and the deploy commands are denied (**person**, SOFT for the deny rules (best effort); HARD where production credentials live only in the CI environment, blocks: false) | H12 | [S62][S26] |
| T13 | Merged (ready to release) | Removed | story, bug, chore, spike, hotfix | The PO decides not to release: a linked revert chore is created and goes through T6-T10 itself (review, Go) | Product Owner; agent no | Decision: remove, revert chore key → `comment; files: ## Log`; revert chore → `tracker item; files: docs/backlog/<key>.md`; status Removed → `Status / State / Project Status; files: **Board:**` | work-process:move refuses T13 without a linked revert chore; the revert itself needs H11 and H12 (**script**, HARD for the link; the revert is HARD through H11 and H12, blocks: true) | H16 | [S20][S29] VAL-FIX: M4 |
| T14 | In progress | Refining (ALIGN: handover: way back, ../common/handover.md section 4) | story, bug, chore, spike | The Developer finds the item too big or the spec wrong and returns it to the PO | Developer; agent yes: after the Developer's decision | reason and open questions → `comment; files: ## Log`; status Backlog → `Status / State / Project Status; files: **Board:**`; spec:ready removed → `label spec:ready; files: **Status:**`; iteration cleared → `iteration field; files: **Iteration:**`; Returned: <key> → `docs/iterations/<id>.md` | work-process:move removes spec:ready; a new Ready needs a new PO approval (handover-ready again; ALIGN: handover) (**script**, HARD, blocks: true) | H7 or H10 option 'return' | [S7][S64] |
| T15 | In progress | Backlog | story, bug, chore, spike, feature, epic | The PO stops a started item; the work folder and the branch stay | Product Owner; agent yes: after the PO's words | Decision: stop → `comment; files: ## Log`; status Backlog → `Status / State / Project Status; files: **Board:**`; iteration cleared → `iteration field; files: **Iteration:**` | the person's typed decision, recorded by the UserPromptSubmit hook decisionlog.py; work-process:board lists the move and its actor the next day (**person**, SOFT, blocks: false) | H16 | [S5] VAL-FIX: M2 |
| T16 | In progress | Removed | hotfix | The incident owner ends the hotfix without a code change: mitigated by a rollback, or not an incident after all; a follow-up item gets a source: link | Incident owner; agent no | Decision: mitigated or not an incident; follow-up key → `comment; files: ## Log`; status Removed → `Status / State / Project Status; files: **Board:**` | incident owner's typed decision, UserPromptSubmit record (**person**, SOFT, blocks: false) | H13 | [S62] VAL-FIX: M4 |
| T17 | In review | Backlog | story, bug, chore, spike, hotfix | The PR is closed without a merge (the PO stops it, or the approach is rejected) | Product Owner; agent yes: when the tool shows the PR closed | Decision: stop, PR link → `comment; files: ## Log`; status Backlog → `Status / State / Project Status; files: **Board:**` | the PR state closed-not-merged is read from the git host (**script**, HARD for the PR state; the PO's decision is SOFT, blocks: true) | H16 | [S5] |
| T20 | Backlog | In progress (ALIGN: handover: the expedite exception) | hotfix | Production is harmed now: the incident owner accepts the hotfix; it skips Ready and the iteration plan | Incident owner; agent no | assignee named by the incident owner; agent marker → `assignee; files: **Agent:**`; status In progress → `Status / State / Project Status; files: **Board:**`; run.md header → `docs/work/<item>/`; incident owner, rollback option → `comment; files: ## Log`; class expedite → `priority or label class:<name>, due date; files: **Class:**, **Due:**`; Expedite added, PO informed → `docs/iterations/<id>.md`; route hotfix → `docs/flow/<slug>.md` | work-process:move: at most 1 hotfix In progress; it may pass the In progress limit (**script**, HARD for the count; the acceptance is SOFT, blocks: true) | H13 | [S62][S67] |
| T21 | Backlog | Removed | hotfix | The incident owner decides it is not an incident (it may come back as a bug) | Incident owner; agent no | reason; link to the new bug request → `comment; files: ## Log`; status Removed → `Status / State / Project Status; files: **Board:**` | incident owner's typed decision, UserPromptSubmit record (**person**, SOFT, blocks: false) | H13 | [S62] VAL-FIX: M2 |
| T22 | Refining | In progress (ALIGN: handover: new states) | feature, epic | The first child item enters In progress | AI agent; agent yes: roll-up | status In progress → `Status / State / Project Status; files: **Board:**` | work-process:move reads the child states; a parent does not count in WIP (**script**, HARD, blocks: true) | - | [S64] |
| T23 | In progress | Done (in production) | feature, epic | Each child is Done or Removed, and the PO confirms the outcome at the iteration review | Product Owner; agent no | status Done → `Status / State / Project Status; files: **Board:**`; outcome line → `docs/iterations/<id>.md`; RESULTS: children and releases → `comment; files: ## Log` | children check: no open child (**script**, HARD for the children; the PO's approval is SOFT (HARD when the iteration record merges by PR), blocks: true) | H14 | [S2][S64] |

Not allowed (DESIGN): Backlog to In progress without Ready (except hotfix T20); Done or Removed to any state [S62]; In review to Done; an agent move into Ready, Done, or Removed without the person's decision of the same row (except T11 case a).

### 3.2 Comment templates (tracker comment; Files mode: a `## Log` line)

Posting follows the plan: `Tracker posts: ask` [S62]. A DECISION draft is shown in the decision message, so the person's answer is also the yes for that post (DESIGN: no extra turn). BLOCKED is a fact, not a decision: posted at once (DESIGN; VAL-FIX: M5). RESULTS: one yes per release (H18).
- DECISION: `Decision: <ready|park|remove|stop|split|mitigated> by <name> (<date>). Reason: <one line>. Flow: <docs/flow/slug.md>`; BLOCKED: `Blocked: waiting for <what>; owner: <name>; since <date>`; `Unblocked <date>: <what changed>` [S12]; RESULTS: `Done: <what>; PR <link>, merge <sha>; tests <n> of <n>; review <result>; release <record>; undo: <revert or flag>`, each number from a command output [S62]; SPLIT: `Split by <PO> (<date>) into <keys>; reason: <rule or size>` [S11]; ROLLBACK: `Rolled back <date> by <name or pipeline>; reason: <check output>; follow-up: <key>` [S62]

### 3.3 Repository files and Files mode

`docs/flow/<slug>.md` and `docs/work/<item>/` [S62][S64]; `docs/iterations/<id>.md` (Plan, Added, Returned and carried over, Review, Retro) (DESIGN: GitHub iterations hold only a name and dates [S47]); `docs/releases/<version-or-date>.md` [S62]; `CHANGELOG.md`; `.claude/process.json` and `## Process`; `.work-process/` (git-ignored).
Files mode: each item is `docs/backlog/<key>.md`. `**Status:**` keeps `spec:draft|spec:ready` of backlog-push and refine; the board state is a separate `**Board:**` line, plus `**Assignee:**` (the named person; TEST-FIX: C12), `**Iteration:**`, `**Class:**`, `**Due:**`, `**Size:**`, `**Blocked:**`, `**Agent:**`, and a `## History` table (date, from, to, actor). Key: `<prefix>-<n>`, the prefix from `## Process`, n the next free number in `docs/backlog/` (TEST-FIX: C12; `backlog-push` files mode writes numbered files in the work folder today [S64], so it changes, 3.6). Where the moves live (TEST-FIX: C12; DEFAULT (owner may change): the board must be visible to the whole team without a direct push to a protected main): moves up to Ready and the iteration lines go to the default branch with the refine or planning PR; moves from T4 on are committed on the item branch; `work-process:board` builds `docs/board.md` from the newest `## History` row of each item over the default branch and the open item branches. The rank is the order of `docs/backlog/order.md` (VAL-FIX: M7). A text-file backlog is within the definition [S5]. `docs/board.md` is generated (DESIGN after the card wall of [S66]).

### 3.4 Checks: mechanism and limits

- **Scripts that exist** [S64]: `workcheck.py`, `speclock.py`, `guard.py` (a PreToolUse hook that fails open), `specsync.py`, `backlogcheck.py`. **New** (VAL-FIX: F14): `readycheck.py`, `pathcheck.py`, `flowstate.py` (plan [S62]), `flowmetrics.py`; the count and row checks live inside `work-process:move`.
- **Optional move guard** (A11, off by default; DESIGN: light): the PreToolUse project hook workguard.py with `onFailure: "block"` (v2.1.295; v2.1.328 for mcp_tool) that exits 2 on a tracker write without a fresh move token [S25]. ALIGN: B3, B4: /setup registers it as a project hook, so with `.claude/process.json` missing or not valid it exits 2; only the SessionStart plugin hook exits 0 without the file [S25]. A matcher on tracker tool names does not stop `gh`, `az`, `glab`, `curl`, or the web UI; deny rules on Bash patterns are best effort [S26]. The real gates are server side: branch rules [S29][S30][S33][S35], environment approvals [S32][S34][S36], Jira conditions [S37]. E2 audits moves and actors afterwards.
- **Unattended runs** (VAL-FIX: M8): `permissions.denyInsteadOfPrompting` has scope "User or managed" [S68], so a project file cannot set it. Setup shows the user-level command, or schedules runs in dontAsk mode or with `-p`, where an ask becomes a denial [S26].
- **CODEOWNERS** on `.claude/`, `docs/iterations/`, and the spec lock [S31].

### 3.5 Tracker mapping

| State | Jira | Azure DevOps (Agile) | GitHub | GitLab | Linear | Files |
|---|---|---|---|---|---|---|
| Backlog (ALIGN: handover) | Backlog (status category To Do) | New (Basic process: To Do), board column Backlog | Project field Status: Backlog | status Backlog (category To do) | Backlog (type backlog) | **Board:** backlog |
| Refining (ALIGN: handover) | Refining (custom status, category To Do) | New (Basic: To Do) + tag spec:draft, board column Refining | Project field Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| Ready for development (ALIGN: handover) | Ready (custom status, category To Do) | Scrum process: Approved; Agile and Basic process: New (To Do) + tag spec:ready, board column Ready | Project field Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| In progress | In Progress (+ flag for blocked) | Active (+ tag Blocked) | open + Project Status In progress (+ label blocked) | status In progress (+ label blocked) | In Progress (type started) (+ label blocked) | **Board:** in-progress |
| In review | In Review (In Progress category, custom) | Resolved + board column In review | open + Project Status In review | status In review (In progress category) | In Review (type started) | **Board:** in-review |
| Merged (ready to release) | Merged (In Progress category, custom) | Resolved + board column Merged | open + Project Status Merged (PR with Refs; 'Pull request merged' workflow off) | status Merged (In progress category) | Merged (type started; PR merged automation set to this status) | **Board:** merged |
| Done (in production) | Done (Done category, right-most column) | Closed | closed as completed + Project Status Done | status Done (closes the item) | Done (type completed) | **Board:** done |
| Removed | Won't Do (Done category, resolution Won't do) | Removed | closed as not planned | status Won't do (Canceled category) | Canceled (type canceled) | **Board:** removed |

Notes. Jira: categories To Do, In Progress, Done; only the right-most column counts as complete, so Done and Won't Do share it and `flowmetrics.py` counts by status [S38][S39][S40]; the iteration is the Sprint field of a Scrum board; setup tests that the field exists, else a fix version or a label `iteration-<id>` (VAL-FIX: F16). Azure DevOps Agile: New, Active, Resolved, Closed, Removed; Resolved = "all associated tasks" done and "unit tests pass", Closed = the PO agrees on the acceptance criteria [S42]. Here Resolved holds In review and Merged, which is earlier than in S42, and Closed comes with the Go; the PO's acceptance moves to Ready (H3) plus the locked tests and the batched look at E4 (DESIGN, Q3; VAL-FIX: F15). GitHub: the issue statuses are a preview with a fixed set [S48], so Project Status options are used; "Pull request merged" sets Done by default [S46], so setup turns it off and PRs use `Refs #n` (DESIGN); the Iteration field has dates only [S47]. GitLab: categories Triage, To do, In progress, Done, Canceled; custom statuses need Premium or Ultimate [S49]; on Free, scoped labels `workflow::<state>` (DESIGN [S49]); iterations of 1 to 4 weeks [S50]. Linear: status types from a search summary only, verify at setup [S54]; cycles of 1 to 8 weeks roll unfinished issues over [S52], so E4 clears the cycle of not-started items before the close (Q7); the PR merged automation is set to Merged [S56]; a delegated agent keeps a human assignee [S55].

### 3.6 Plugin mapping

| Step | Skill | Status | Note |
|---|---|---|---|
| E5 | `delivery-flow:flow` | new | Intake, route, Grill 1 in the route message. When '## Process' names a process, flow and update-item call work-process:move for every status write; the two facts of '## Tracker' give way to the map of process.json (VAL-FIX: M6). Plan phase 1. |
| handover-ready, E3 | `product-flow:refine` | change | One question message, then 'Is this item ready to build?' in its own message; only refine sets spec:ready. After the PO's "ready <key>", call work-process:move (Jira option: stop after the label). readycheck.py per type (ALIGN: handover). |
| handover-ready | `product-flow:backlog-push` | change | Push at H3 with rank and class; accept chore and spike types. Files mode: write `docs/backlog/<key>.md` with the key scheme of 3.3, not numbered files in the work folder (TEST-FIX: C12). |
| B1-B7, T5, T8, T9, T13-T17, T21, T22 | `work-process:move` | new | The one way to change a state: row check, hard check, comment template (DECISION), ## History line. B5 (when a rule changes), B6, and T14 remove spec:ready; T5 blocked flag with BLOCKED facts; T8 reads the merged state from the git host; T9 solo row (agent-review job written by work-process:process-setup); T13 requires the linked revert chore; T16 hotfix end and T21 DECISION by the incident owner; T17 reads closed-not-merged; T22 parent roll-up (ALIGN: handover). |
| B4 | `product-flow:user-story` | change | Size test 'fits one week' from ## Process instead of 'one sprint'; backlogtree.py split check. |
| E1 | `work-process:cycle` | new | Mode plan: candidates in rank, team forecast, iteration record. |
| T4 | `dev-flow:build` | change | Take the next item by the pull order when no key is given; agent marker; plan gate after the design approvals. MISSING today: a spike route (build covers story, bug, task, chore: build SKILL.md:3); add a spike mode (time box, spike.md, no spec lock); until then the spike runs in the light form in the session (4.4) (TEST-FIX: C7). Answer sheet only for H7 (2.7) (TEST-FIX: C11). |
| T4 | `dev-team:deliver-story` | exists | Team mode for large items (G1, G2). |
| E8 | `ux-design:ux-design` | exists | Design spec, mockups, Approved: line. |
| T6 | `dev-flow:build` | exists | Final gate scripts; build opens no PR. |
| T6 | `delivery-flow:flow` | new | Final gate question (mode ask) and the PR with Refs. |
| T7 | `dev-flow:review-comments` | exists | Review comments with the round cap; a product question goes to H9. |
| T10 | `delivery-flow:prepare-release` | new | Release record, Go, post-deploy check, RESULTS. Plan phase 4. |
| T10 | `dev-docs:doc-changelog` | exists | Release note text. |
| T11 | `delivery-flow:flow` | new | pathcheck.py and flowstate.py check --final. |
| T12 | `delivery-flow:prepare-release` | new | Rollback record; follow-up drafted by product-flow:bug-item; refuses a Go while a T12 item has no merged follow-up (TEST-FIX: C6). |
| T20 | `product-flow:bug-item` | change | Hotfix form; the incident owner approves. |
| T23 | `work-process:cycle` | new | Mode review lists parents with no open child. |
| E2 | `work-process:board` | new | Daily deviation list and move audit. |
| E4 | `work-process:cycle` | new | Mode review and retro; flowmetrics.py for the 6 core metrics. |
| E6 | `delivery-flow:prepare-release` | new | Option B of the plan. |
| E7 | `delivery-flow:operate` | new | Learn after release. Plan phase 6. |

### 3.7 New parts (VAL-FIX: M9: at most 4 new skills and 4 new scripts, no hook by default)

- **work-process:move.** The one way to change a state. Input: key, target, reason. Output: status write (or `**Board:**`), comment template, `## History` line, `Item status:` line in the flow file. Checks: the row exists for the type; its script check passes; WIP count; for a person row, the decision is in the decision log (SOFT); writes the move token when the guard is on.
- **work-process:board.** E2. Output: deviation list and move audit. Never moves an item.
- **work-process:cycle.** Modes plan (E1), review and retro (E4, T23). Output: iteration record; carried-over lines; chore items for actions. Checks: each feedback item has a `source:` link; a new record needs the Review and Retro sections of the previous one.
- **work-process:process-setup.** Layer 4, started by `dev-setup:setup` through "Setup steps of other plugins" [S64]. Check: `processcheck.py` 0 errors.
Changes: `product-flow:refine`, `backlog-push`, `user-story`, `bug-item`, `dev-flow:build`, `dev-setup:setup` (3.6) [S64].

## Layer 4: Setup

### 4.1 Questions (one message, recommended answers; found facts are not asked) [S64]

| No | Question | Recommended answer | Source |
|---|---|---|---|
| A1 | Names: PO, PO deputy, Developers, reviewers, release approver, incident owner, designer and tech lead if any | from git authors and the tracker; incident owner = release approver; PO deputy: a named person or none (TEST-FIX: C9) | [S5][S62] |
| A2 | Iteration length and start day | 1 week (1-3 people), 2 weeks (4-9) | [S2][S4] DESIGN |
| A3 | Tracker and state map (3.5); create missing statuses? | the map; status changes shown as admin commands | [S37][S41][S46][S49][S52] |
| A4 | WIP caps | In progress = Developers; In review = reviewers; solo: In review = 1 (TEST-FIX: C8) | [S18] DESIGN (VAL-FIX: B1) |
| A5 | Definition of Done: 7 default items; add items? | the default | [S6] |
| A6 | Tracker posts: ask, or auto for status and RESULTS (ALIGN: F1-F4) | ask | [S62] |
| A7 | Release: none, prepare, or pipeline; approver; post-deploy check; rollback; docs paths for T11 | prepare, with the approver's name | [S62] |
| A8 | Grills before Story and before Build | on | [S63] |
| A9 | Final gate: ask (plan default) or pr | ask until the owner decides Q4 | [S62] DESIGN |
| A10 | Solo mode (only with 1 Developer) | on, with the agent-review job | DESIGN (Q1) |
| A11 | Optional move guard hook | off (light default) | DESIGN [S25] |
| A12 | A separate tracker account for the agent | yes | DESIGN (2.6 c) |
| A13 | Jira only: the PO makes the Ready transition (HARD H3) | offered | [S37] (VAL-FIX: M1) |
| A14 | Offered metrics (SLE, Little's Law check, review wait, recovery time, velocity) | off | [S12][S23] (VAL-FIX: F26) |

### 4.2 Files and settings written (shown first, written after the yes, never overwritten) [S64]

- `.claude/rules/delivery.md`, `## Process`: `Process: agile`, names, iteration, caps, DoD, posts, final gate mode, solo flag, release mode, docs paths. Rules files are context, not enforcement [S25].
- `.claude/process.json`: this model with the team values; CI runs `processcheck.py` on it.
- `.claude/settings.json`: the UserPromptSubmit hook decisionlog.py (audit, fail open, answers to an open stop only); deny rules for `gh pr merge`, the deploy commands, and tracker CLI edits (best effort) [S26]; the move guard workguard.py only with A11. The SessionStart board brief (matcher `startup|resume|compact`, context only) is the plugin hook [S25]. Hook scripts in `.claude/hooks/`, CI scripts in `.dev-flow/` (ALIGN: B2, B3, B9).
- User level (VAL-FIX: M8): the command for `permissions.denyInsteadOfPrompting`, shown, not written [S68]; scheduled runs use dontAsk or `-p` [S26].
- `.gitignore`: `.work-process/`; `docs/iterations/<first-id>.md`; `docs/backlog/order.md` in Files mode.
- CI: `processcheck.py` next to the speclock job [S64]; in solo mode the agent-review job as a required check.
- Server and tracker rules as exact commands, applied by a person with admin rights (DESIGN): branch rule, environment, CODEOWNERS, Jira condition; then the dry-run PR test of 2.6 (b).

### 4.3 Hard checks offered

| Check | Mechanism | Default |
|---|---|---|
| Ready check per type, WIP count, row check | `readycheck.py`, `work-process:move` [S64] | on |
| Final gate scripts, locked tests | `workcheck.py`, `speclock.py`, `guard.py` [S64] | on (exist) |
| No-deploy rule of T11 | `pathcheck.py` | on |
| Agent never merges or deploys | deny rules, best effort [S26] | on |
| PR approval by a non-author; required checks | ruleset, branch protection, approval rules, branch policies [S29][S30][S33][S35] | offered; needed for HARD H11 |
| Production approval | environment reviewers, deployment approvals, approvals and checks [S32][S34][S36] | offered with a pipeline; needed for HARD H12 |
| CODEOWNERS on process files | [S31] | offered |
| PO-only Ready transition (Jira) | condition [S37] | offered |
| Move guard hook | PreToolUse + token [S25] | offered (off) |
| Unattended denial instead of a prompt | user-level setting or dontAsk [S26][S68] | offered (VAL-FIX: M8) |
| Solo agent-review required check | CI job [S29] | on in solo mode |

### 4.4 Delivery order

First the /flow plan: phase 1 (`flow`, PR step) for T6, T11, E5; phase 4 (`prepare-release`) for T10, T12, E6; phase 6 (`operate`) for E7 [S62]. Then `work-process`: `move` and `readycheck.py`, then `work-process:board`, then `iteration`, then `process-setup` with the `dev-setup` row (DESIGN). A missing part runs in the light form in the session, never as a stop [S62].

## Open questions (owner decisions)

- Q1 Solo developer. Recommended: solo mode (agent-review job as a required check, own merge, Go as the human check). Reason: a non-author approval needs a second person [S20]. Default applied: solo mode, In review cap 1 (case C8). ALIGN: E: this is the common solo path.
- Q2 Iteration end: carry started items over (recommended, DESIGN) or stop them as the timebox rule says [S9]. Default applied: carry over (case C13).
- Q3 PO acceptance: at Ready plus locked tests and batched at E4 (recommended), or per item before release as in Azure DevOps Agile [S42] (+1 stop per item). Default applied: at Ready plus locked tests, batched at E4 (cases C1, C13).
- Q4 Final gate (VAL-FIX: M5): recommended "pr" for this light process (the agent opens the PR when the scripts pass; the HARD review H11 is the decision; DORA favours peer review in the work over extra approvals [S20]); it departs from the plan's final gate question [S62], so the default stays "ask" until you decide. Default applied: ask (cases C1-C11; case C11 also walks mode pr).
- Q5 Does GitHub (outside Copilot PRs) and Azure DevOps refuse the author's own approval? Not in the sources read; setup tests it with a dry-run PR, and H11 stays SOFT until it passes (VAL-FIX: F25). Default applied: SOFT until the setup test passes (cases C1, C4).
- Q6 Plugin name `work-process`, one skill set for all processes. Default applied: `work-process` (all cases).
- Q7 Linear cycles roll unfinished issues over [S52]: clear not-started items before the close (recommended) or accept the roll-over. Default applied: clear before the close, on every tracker (case C13).
- Q8 Jira Ready (VAL-FIX: M1): the PO's own transition (HARD, one click for the PO) or the agent's move after the PO's message (SOFT, the default). Default applied: the agent's move after the PO's message (case C1).
- Q9 PO absent (TEST-FIX: C9): a named PO deputy answers the PO stops, or PO stops wait. Default applied: a deputy named at setup; without one, PO stops wait and E1 keeps the rank.
- Q10 Files mode (TEST-FIX: C12): where the moves are committed. Default applied: up to Ready on the default branch by PR; from T4 on the item branch; work-process:board reads all open branches.
- Q11 After a rollback (TEST-FIX: C6): how long main may wait for the fix before the PO chooses a revert. Default applied: 2 working days.
- Q12 A second incident while a hotfix is In progress (TEST-FIX: C10). Default applied: max 1 hotfix stays; mitigate by rollback or wait; a start at once only with `expedite <key> over <first key>` (ALIGN: L3).

## Sources

S62 to S64 are internal design inputs. S58 to S61 are studies of different strength (see each title); S22 is vendor data; S65 is an opinion and supports only a DESIGN choice. Ids that the revision no longer cites were removed from the list (VAL-FIX: M10). UNVERIFIED claims of the research are not used.

- S1. Manifesto for Agile Software Development. https://agilemanifesto.org/ (2001).
- S2. Principles behind the Agile Manifesto. https://agilemanifesto.org/principles.html (2001).
- S3. Agile Alliance, Agile 101. https://www.agilealliance.org/agile101/ (read 2026-12-19).
- S4. Agile Alliance glossary: Iteration. https://www.agilealliance.org/glossary/iteration/ (read 2026-12-19).
- S5. Agile Alliance glossary: Backlog. https://www.agilealliance.org/glossary/backlog/ (read 2026-12-19).
- S6. Agile Alliance glossary: Definition of Done. https://www.agilealliance.org/glossary/definition-of-done/ (read 2026-12-19).
- S7. Agile Alliance glossary: Definition of Ready. https://www.agilealliance.org/glossary/definition-of-ready/ (read 2026-12-19).
- S8. Agile Alliance glossary: Velocity. https://www.agilealliance.org/glossary/velocity/ (read 2026-12-19).
- S9. Agile Alliance glossary: Timebox. https://www.agilealliance.org/glossary/timebox/ (read 2026-12-19).
- S10. Agile Alliance glossary: Extreme Programming (XP). https://www.agilealliance.org/glossary/xp/ (read 2026-12-19).
- S11. Agile Alliance glossary: INVEST. https://www.agilealliance.org/glossary/invest/ (read 2026-12-19).
- S12. The Kanban Guide v2025.5 (Vacanti, Coleman). https://kanbanguides.org/the-kanban-guide/2025.5 (2025-05-01).
- S13. The Scrum Guide (Schwaber, Sutherland), contrast only. https://scrumguides.org/scrum-guide.html (2020-11).
- S14. Martin Fowler, Continuous Delivery. https://martinfowler.com/bliki/ContinuousDelivery.html (2014-08-12).
- S15. DORA, software delivery metrics. https://dora.dev/guides/dora-metrics/ (2026-01-05).
- S16. DORA capability: Continuous delivery. https://dora.dev/capabilities/continuous-delivery/ (read 2026-12-19).
- S18. DORA capability: Work in process limits. https://dora.dev/capabilities/wip-limits/ (read 2026-12-19).
- S19. DORA capability: Working in small batches. https://dora.dev/capabilities/working-in-small-batches/ (2025-12-08).
- S20. DORA capability: Streamlining change approval. https://dora.dev/capabilities/streamlining-change-approval/ (2025-10-30).
- S22. Faros AI, The AI Productivity Paradox Report 2025 (vendor, correlational). https://www.faros.ai/blog/ai-productivity-paradox-report-2025 (2025-07-23).
- S23. J. D. C. Little, A Proof for the Queuing Formula L = lambda W, Operations Research 9(3). https://ideas.repec.org/a/inm/oropre/v9y1961i3p383-387.html (1961-06).
- S24. Claude Code Docs, Best practices. https://code.claude.com/docs/en/best-practices (read 2026-12-19).
- S25. Claude Code Docs, Hooks reference. https://code.claude.com/docs/en/hooks.md (read 2026-12-19 (Claude Code 2.1.353)).
- S26. Claude Code Docs, Configure permissions; Permission modes. https://code.claude.com/docs/en/permissions.md (read 2026-12-19).
- S27. Claude Code Docs, Tools reference (AskUserQuestion behavior). https://code.claude.com/docs/en/tools-reference.md (read 2026-12-19).
- S28. Claude Code Docs, Subagents. https://code.claude.com/docs/en/sub-agents.md (read 2026-12-19).
- S29. GitHub Docs, Available rules for rulesets. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets (read 2026-12-19).
- S30. GitHub Docs, About protected branches. https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches (read 2026-12-19).
- S31. GitHub Docs, About code owners. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners (read 2026-12-19).
- S32. GitHub Docs, Managing environments for deployment. https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment (read 2026-12-19).
- S33. GitLab Docs, Merge request approval rules. https://docs.gitlab.com/ee/user/project/merge_requests/approvals/rules.html (read 2026-12-19).
- S34. GitLab Docs, Deployment approvals. https://docs.gitlab.com/ci/environments/deployment_approvals/ (read 2026-12-19).
- S35. Microsoft Learn, Set and manage branch policies. https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops (2026-11-09).
- S36. Microsoft Learn, Pipeline deployment approvals. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops (2026-12-03).
- S37. Atlassian, Configure advanced work item workflows (conditions, validators). https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/ (read 2026-12-19).
- S38. Atlassian, Configure columns (Jira Software Cloud). https://support.atlassian.com/jira-software-cloud/docs/configure-columns/ (read 2026-12-19).
- S39. Atlassian, What is a simplified Jira workflow?. https://support.atlassian.com/jira-software-cloud/docs/what-is-a-simplified-jira-workflow/ (read 2026-12-19).
- S40. Atlassian, Default statuses, priorities and resolutions. https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-statuses-priorities-and-resolutions/ (read 2026-12-19).
- S41. Microsoft Learn, Default processes and process templates. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/choose-process?view=azure-devops (2026-11-03).
- S42. Microsoft Learn, Agile workflow in Azure Boards. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process-workflow?view=azure-devops (2026-11-03).
- S43. Microsoft Learn, How workflow category states are used. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories?view=azure-devops (2026-11-03).
- S44. Microsoft Learn, Set WIP limits in Azure Boards. https://learn.microsoft.com/en-us/azure/devops/boards/boards/wip-limits?view=azure-devops (2026-11-03).
- S45. Microsoft Learn, Add a custom rule to a work item type. https://learn.microsoft.com/en-us/azure/devops/organizations/settings/work/custom-rules?view=azure-devops (2026-11-03).
- S46. GitHub Docs, Using the built-in automations (Projects). https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-built-in-automations (read 2026-12-19).
- S47. GitHub Docs, About iteration fields. https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-iteration-fields (read 2026-12-19).
- S48. GitHub Community, Public preview: Issue statuses (maintainer post; preview). https://github.com/orgs/community/discussions/212171 (2026-11-05).
- S49. GitLab Docs, Status (work items). https://docs.gitlab.com/ee/user/work_items/status.html (read 2026-12-19).
- S50. GitLab Docs, Iterations. https://docs.gitlab.com/ee/user/group/iterations/ (read 2026-12-19).
- S52. Linear Docs, Use cycles. https://linear.app/docs/use-cycles (read 2026-12-19).
- S54. Linear Docs, Issue status (search-engine summary only; verify at setup). https://linear.app/docs/configuring-workflows (read 2026-12-19).
- S55. Linear Docs, Assign and delegate issues. https://linear.app/docs/assigning-issues.md (read 2026-12-19).
- S56. Linear Docs, GitHub integration (PR automations). https://linear.app/docs/github.md (read 2026-12-19).
- S57. GitHub Docs, Review Copilot pull requests. https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/review-copilot-prs (read 2026-12-19).
- S58. METR, Early-2025 AI and experienced open-source developers (RCT, n=16). https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (2025-07-10).
- S60. Dyba, Dingsoyr, Empirical studies of agile software development: a systematic review. https://ntnu.no/wiki/download/attachments/78978214/TorgeirDings%C3%B8yr_EmpiricalStudiesOfAgileSoftwareDevelopment.pdf (2008).
- S61. Verwijs, Russo, A Theory of Scrum Team Effectiveness (arXiv 2105.12439 v3, observational). https://arxiv.org/abs/2105.12439 (2022-04-27).
- S62. Internal plan: one workflow /flow (plan-final-v2: stages, step vocabulary, way of working, release). internal note, not published: round2/plans/plan-final-v2.md (2026-12-19).
- S63. Internal plan: revision v3, the two grills. internal note, not published: round2/plans/plan-v3-grill.md (2026-12-19).
- S64. Internal: plugin fit (what the plugins do today; file:line evidence). internal note, not published: processes/_fit/plugin-fit.md (2026-12-19).
- S65. Hodgson, Your AI agents can deliver; Scrum is what governs them (OPINION). https://www.scrum.org/resources/blog/your-ai-agents-can-deliver-scrum-what-governs-them (2026-10-02).
- S66. DORA capability: Visual management. https://dora.dev/capabilities/visual-management/ (read 2026-12-19).
- S67. Microsoft Learn, Expedite work using swimlanes. https://learn.microsoft.com/en-us/azure/devops/boards/boards/expedite-work?view=azure-devops (read 2026-12-19).
- S68. Claude Code Docs, Settings reference. https://code.claude.com/docs/en/settings-reference.md (read 2026-12-19).
