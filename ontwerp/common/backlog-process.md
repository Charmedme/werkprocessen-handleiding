# The backlog process: from a request to an item that is ready for development

Date: 2026-12-19. Status: design (work folder, no repository change). Scope: the front part of all 5 work processes (kanban, scrum-ai, scrumban, agile, autonomous). Each process uses this file unchanged. A process sets only the 4 numbers of section 9.
Owner rule (2026-12-19): "The intake for the development process is always the same. Making and filling the backlog with items is always the same process. It can be one and the same person who starts from the beginning, or who only makes and checks the items. But the hand-over moment of an item that is ready, to development, must have the same transition (in every process)."
Precedence: an owner rule, then the /flow plan, then common.md, then this file with handover.md and roles.md, then a process.md. A change that follows this file has the mark "ALIGN: handover".
Related files (same folder): handover.md (the one transition "Ready for development"), roles.md (the role catalogue), common.md (proof sources A1-A4, decision words H, stop ids J).

Strength marks. PRIMARY = an official definition. EVIDENCE = a measured study. PRACTICE = common practice with 2 or more independent sources. OPINION = one author. REPO = a file of this repository, read on 2026-12-19. DESIGN = a decision of this file, with its reason. Section 12 has each source with its link, version, and quote. Section 13 has the claims that are not verified; nothing in this file builds on them.

## 1. The process in one view

    request -> [Backlog] -> P1 -> [Refining: Grill 1, Know, write, refine] -> P3 "ready <key>" -> [Ready for development] -> the pull of the process
                  |  ^                    |  (P2 only with an open question)          (transition handover-ready)
                  v  |                    v
              [Removed]   park / return   [Removed] (split, or not needed)

- 3 states: Backlog, Refining, Ready for development. Removed is the exit.
- 2 human stops for one small item: P1 (intake and goal) and P3 (ready). P2 (open questions) only when a question is open.
- 1 door into Ready: the transition handover-ready. No process has a second door.
- After Ready, each process pulls in its own way (handover.md section 6). Before Ready, no process differs.

## 2. The steps

| # | Step | /flow stage | The agent does | The person decides | Check | Output |
|---|------|-------------|----------------|--------------------|-------|--------|
| 1 | Intake | Intake | Writes the request in the words of the requester. Finds the signals (UI, data, security, size). Proposes the item type and the route. Searches for duplicates. | Nothing yet. The requester only gives the request. | The flow file exists with the request and the route line. | Flow file with "**Board:** backlog". A tracker item only when a person made one. |
| 2 | Grill 1, round 1 (the goal) | Intake | Asks at most 5 questions on why, for whom, the measure of success, and what is out of scope. Each question has a recommended answer. The questions are in the same message as the route line. | P1: the PO confirms the route and answers ("ok" takes each recommended answer, "skip" skips the grill), or parks, or removes. | The flow file has the answers or the line "grill-goal: skipped by <name> (<date>)". | Decisions in the flow file. Transition B1 into Refining. |
| 3 | Know | Know | Reads the code, the docs, the decisions, and the current behaviour of the area that the goal touches. Each fact has a source. | Nothing. | Each fact has a file or a link. An open fact is a question. | "Know" facts in the flow file. |
| 4 | Grill 1, round 2 (the gaps) | Know | Asks only what Know did not settle: the effect on other modules, roles, and screens. | P2 (only when a gap exists): the PO answers in one message. | 0 open blocking questions. | Decisions in the flow file or the intent file. |
| 5 | Write the items | Story | Writes the item with the skill of its type: user-story, bug-item, feature, epic (to-backlog for an idea). A story or a bug gets acceptance criteria and a Gherkin Behaviour spec. A chore gets a "## Checks" table. A spike gets a question, a time box, and a decision line. | Nothing yet. | backlogcheck.py 0 errors; specsync.py check 0 errors (story, bug). | The draft item with the status spec:draft. |
| 6 | Refine (three amigos) | Story | Runs the refine pass of shared/refine.md: read, review by a fresh sub-agent, search the decisions, collect the questions, change the item. The 3 views are business (the BA hat in the main session), development, and testing (the reviewer; section 5). At most 3 rounds. | P2: the PO answers all open product questions in one message. | 0 open questions. Each criterion has a rule. Each limit has a scenario below, at, and above it. At most 8 criteria and 7 rules, else split. | The changed item. The questions comment when the PO is not in the session. |
| 7 | Approve (the hand-over) | Story | Shows the exact text (or the changes of a long item), the result of readycheck.py, and the push summary when the item is new. Asks in a message of its own: "Is this item ready to build?" | P3: the PO types "ready <key>" (or moves the item to Ready with the own tracker account), or "change <text>", "split <key>", "park <key>", "remove <key> <reason>". | The contract of handover.md section 2 (readycheck.py exit 0). | spec:ready, the "Approved:" line, the hand-over comment, the state Ready. Transition handover-ready. |

Sources of the steps. Steps 1-4: REPO-PLAN plan-v3-grill.md section 2 and 2.1 (Grill 1 in two rounds around Know; "ok" and "skip"). Steps 5-7: REPO shared/refine.md sections "Ready" and "Steps" (the 4 conditions of ready; the review by a new sub-agent; one message with all questions; "Is this item ready to build?" in a message of its own; at most 3 rounds), and REPO backlog-push SKILL.md steps 4-6 (duplicate check, approval of the exact list, the status label). The limit "8 criteria and 7 rules": REPO-PLAN plan-final-v2.md section 4, row "Business analyst", step 5.

Depth by size (REPO to-backlog SKILL.md: "Sets the depth by size"). A small item (one story, a bug, a chore) can pass steps 1-7 in one sitting: P1 and P3 are then 2 messages in one session, and the tracker item is made one time, at P3, in the state Ready. A feature or an epic takes more sittings, and its children pass steps 5-7 each.

## 3. Who does it: the two modes

The process is the same in both modes. Only the number of people differs. Setup stores the mode in .claude/process.json, key backlog.mode.

| | Mode "one": one person from the start | Mode "po-ba": a person who only makes and checks the items |
|---|---|---|
| Who brings the request | The same person. | Anyone: a user, a stakeholder, a developer, an alert. The request waits in Backlog. |
| Who works on the item | The person, with the agent as BA hat. | A PO or a business analyst (BA), with the agent. The BA prepares; the BA does not approve. |
| Who decides P1, P2, P3 | The person (PO hat). | The PO. One named person [SG20: "The Product Owner is one person, not a committee."]. The PO can let the BA do the work [SG20: "The Product Owner may do the above work or may delegate the responsibility to others."], but the "ready" stays with the PO or the named deputy (common.md A10). |
| Where the PO answers | In the session. | In the own session, or on the item with the own tracker account (a comment "ready: <key>", or the move to Ready). The BA session waits; the board brief lists the item under "waits for a person". |
| The 3 amigo views | Agents give the development view and the test view. | The same. Option backlog.amigos = people: a named developer and a named tester read the draft before P3 (section 5). |
| Human stops for a small item | 2 (P1, P3); P2 on a gap. | 2 for the PO (P1, P3); P2 on a gap. The BA has no stop: the BA does and checks. |
| Proof | A1 typed text (SOFT), then the later stops of the process (P10, P11) give the HARD proof. | A3 own tracker account (HARD with a Jira condition or a bot account for agents), or A2 in Files mode with a protected branch; else A1 (SOFT). |

DESIGN: the mode changes no state, no transition, and no check. Reason: the owner rule says that it is the same process for one person and for a person who only makes and checks the items.

## 4. The states (one set)

| Id | Name on the board | Meaning | Enters | Leaves | Owner | Limit |
|----|-------------------|---------|--------|--------|-------|-------|
| backlog | Backlog | A request or an item that nobody refines now. It is an option: it can be removed at no cost [KU21: "They are managed in the upstream part of the Kanban system."]. The PO orders it. | A new request (flow file or a tracker item with spec:draft); a parked item; an item that comes back from a later state by a rule of the process. | B1 to Refining; B3 to Removed; a hotfix leaves by the expedite transition of the process (handover.md section 5). | PO | none |
| refining | Refining | The steps 2-7 run for this item. | B1; B5 from Ready; the way back from development (handover.md section 4). | handover-ready to Ready; B2 to Backlog; B4 to Removed; a parent (feature, epic) leaves by the parent transition of the process. | PO | refining limit (section 9) |
| ready | Ready for development | The contract of handover.md is true and the PO approved the exact text. Nobody started. The process has not pulled it yet. | The first time only by handover-ready. An item that the process pulled and nobody started can come back (the reverse of the pull, for example at the end of a Sprint): that is no new hand-over. | The pull of the process (handover.md section 6); B5 to Refining; B6 to Backlog; B7 to Removed. | PO | none on entry; a maximum for the start of new refinement (section 9) |
| removed | Removed | Not needed, duplicate, or split into children. | B3, B4, B7. | - | PO | none |

Kanban words: Backlog is the pool of options, and Ready holds the items that meet the "ready for delivery" criteria [KU21]. The commitment point of Kanban is after Ready, in the pull (handover.md section 6).

### 4.1 Tracker mapping of the 4 states (the same in each process)

| State | Jira | Azure DevOps | GitHub | GitLab | Linear | Files |
|-------|------|--------------|--------|--------|--------|-------|
| backlog | status Backlog (category To Do) | Scrum process: New. Agile process: New. Basic process: To Do. Board column Backlog. | Project field Status: Backlog | status Backlog (category To do); custom statuses need Premium or Ultimate, else a label and a board list | Backlog (type backlog) | **Board:** backlog |
| refining | custom status Refining (category To Do) | the same state as backlog, board column Refining, tag spec:draft | Status: Refining | status Refining (category To do) | Refining (type backlog) | **Board:** refining |
| ready | custom status Ready (category To Do) | Scrum process: Approved. Agile and Basic process: the same state as backlog, board column Ready. Tag spec:ready. | Status: Ready | status Ready (category To do) | Ready (type unstarted) | **Board:** ready |
| removed | Cancelled or Won't do (category Done, with a resolution) | Removed | issue closed as "not planned" (or duplicate) | status Won't do or Duplicate (category Canceled) | Canceled (type canceled) | **Board:** removed |

Sources of the mapping: [JIRA] "All statuses, even custom statuses you create yourself, must belong to one of three status categories". [ADO-S] "Approved: The item is defined enough for the team to estimate and prepare for sprint planning." [ADO-C] "Map each workflow state to a column. Unmapped states don't appear on the board." [ADO-W]: New and Approved are in the category Proposed; Committed is in the category In Progress. [GH] "You can create single select fields with multiple options". [GL] "Tier: Premium, Ultimate" and "Custom statuses are statuses that you define for a top-level group." Linear: section 13. The label spec:draft or spec:ready is a label (Jira, GitHub, GitLab, Linear) or a tag (Azure DevOps): REPO backlog-push SKILL.md step 6. Setup never changes the tracker workflow; it shows the steps for the tracker admin (common.md F7).

## 5. Refine with three amigos, and example mapping

What the sources say:
- PRACTICE [AA3] "Three amigos refer to the primary perspectives to examine an increment of work before, during, and after development." The 3 views are business, development, and testing. Origin: George Dinwiddie, 2009 [DIN] "these three amigos (to borrow a term from my friends at Nationwide)".
- PRACTICE [WYN] "The bare minimum is your three amigos: a developer, a tester and a product person." [CUC] "A good rule-of-thumb is 3-6 people, but at a bare minimum your Three Amigos should be present".
- PRACTICE [AA3], a known mistake: "Limiting three amigo discussions to only three people." The 3 are views, not a head count.
- OPINION [WYN] Example mapping has 4 kinds of cards: the story, its rules, examples of each rule, and questions. "A small group of amigos should be able to map out a well-understood, well-sized story in about 25 minutes." After that: "we use a quick thumb-vote after 25 minutes to determine whether we think the story is ready to pull into development." One author; the Cucumber documentation [CUC] repeats the method, so it is not an independent second source.
- PRACTICE [CUC] When: "As late as possible before development on a new User Story begins, in order to prevent details from being lost."

How this process uses it (DESIGN, on the repository as it is):

| View | Who gives it | What it checks | Where the result goes |
|------|--------------|----------------|-----------------------|
| Business | The BA hat: the main session, for the PO | The goal, the user, the rules in domain words, the scope | The criteria and the rules of the item |
| Testing | A fresh sub-agent: the reviewer of refine.md step 2 (REPO) | INVEST; a rule for each criterion; a scenario below, at, and above each limit; each word with 2 meanings; each value that is missing | Findings with a level; a product question goes to the PO |
| Development | The same reviewer with a second lens (change: the lens is new, see section 14) | A conflict between the item and a technical fact (a product question by REPO po-questions.md); the size against the limit of 8 criteria and 7 rules; a UI or architecture signal | A product question to the PO, a split proposal, or a flag in the hand-over. A technical question is NOT asked here: it belongs to Grill 2 after the hand-over [REPO-PLAN plan-v3-grill.md section 1: "Grill 2 must never ask a product question again"] |

- The map of example mapping is the item itself: the acceptance criteria and the "Rule:" blocks are the rule cards, the scenarios are the example cards, and the open questions are the question cards. The time box of 25 minutes becomes the cap of 3 refine rounds (REPO refine.md). A story with many open questions is not ready; a story with many rules is too big and is split (the same signals as [WYN]).
- Option backlog.amigos = people (mode "po-ba"): the agent posts one "amigo review" comment with the draft to a named developer and a named tester. They answer within 1 working day, batched in the daily board brief. Their findings enter step 6. This is input, not a stop (common.md J5): no item waits for it longer than 1 working day, and P3 stays the only approval.
- Contradiction, and what is primary. [SG20] says "The Developers who will be doing the work are responsible for the sizing." The Scrum Guide is primary for Scrum only. So this process holds no size call of a person before Ready (autonomous has no developer, and a solo person is the developer). A process that has named developers asks their size call at its pull: scrum-ai keeps the "Size:" line of a Developer as a condition of Sprint Planning (its transition T8).

## 6. A definition of ready, and why this one is small

What the sources say:
- PRIMARY [SG20] The Scrum Guide 2020 has no "Definition of Ready" (the term is not on the page). It says only: "Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection".
- PRIMARY [SG20] "This is an ongoing activity to add details, such as a description, order, and size." (refinement). Version note: the 2017 guide said "Refinement usually consumes no more than 10% of the capacity of the Development Team." [SG17]. The 2020 guide replaced the 2017 guide and has no such number ("10%" is not on the page).
- PRACTICE [AADOR] A Definition of Ready means that "the team makes explicit and visible the criteria (generally based on the INVEST matrix)", and it "avoids beginning work on features that do not have clearly defined completion criteria". [MIT] "In practice, this standard is often referred to as a “Definition of Ready”." INVEST is from Bill Wake, 2003 [WAKE].
- OPINION (the critique) [COHN] "the definition of ready becomes a huge step towards a sequential, stage-gate approach." His advice: "Favor guidelines rather than rules on your Definition of Ready".
- PRIMARY for Kanban [KU21] Replenishment is "reviewing the requested work items that fulfill the “ready for delivery” criteria and selecting the ones to be pulled into the system".
- PRIMARY (DORA capability page) [DORA-SB] "Any batch of code that takes longer than a week to complete and check is too big."

The sources contradict each other on one point: [AADOR] and [KU21] ask for explicit ready criteria; [COHN] warns that such criteria become a gate between phases. None is primary for all 5 processes. This process takes both (DESIGN):
1. The contract is small and each line is a check that a script can run (handover.md section 2). It has no estimate, no finished UX design, no technical design, and no "all dependencies solved" line.
2. Design overlaps with development: the UX design and the technical design come after the hand-over (/flow stages Design and Build). The hand-over carries only the flags "UI work" and "architecture signal".
3. The way back is cheap and has no blame (handover.md section 4): a gap found by development is a normal event with one rule.
4. Refinement is just in time: a new refinement starts only when Ready is below its maximum (transition B1). Ready is a small buffer, not a store.
5. The checkable lines are rules; all other advice in refine.md (INVEST, wording) stays a guideline for the reviewer.

## 7. The transitions (the same ids in each process.json)

| Id | From -> To | Trigger | By | Requires | Writes | Check |
|----|-----------|---------|----|----------|--------|-------|
| B1 | Backlog -> Refining | Start of refinement: the PO confirmed the route (P1), and the item is on top of the PO order or the PO named it | PO; the agent may do the move | P1 on record ("ok", answers, "skip", or "route <route>"; the split approval of B4 is the P1 of each child); Refining is below its limit; Ready is below its maximum (when the process sets one) | state Refining; the flow file (route, Grill 1 answers) | movecheck.py: the decision reference of P1, the Refining count, the Ready count |
| B2 | Refining -> Backlog | The PO parks the item ("park <key>"), or the refine pass reaches 3 rounds with open questions | PO; the agent may do the move | the decision of the PO, or the cap report of cycle.md | state Backlog; the decision comment with the open questions; the label stays spec:draft | none (a move back to an option costs nothing) |
| B3 | Backlog -> Removed | The PO declines or removes ("remove <key> <reason>") | PO | the decision of the PO with a reason | state Removed with the resolution; the decision comment | movecheck.py: the decision reference of the PO with a reason |
| B4 | Refining -> Removed | The item is too big and the PO approves the split ("split <key>"), or the PO removes it | PO | split: each child exists (pushed after the yes of the PO to the exact list) with a "split from" link, and starts in Backlog; remove: a reason | state Removed (resolution split, or the reason); the decision comment with the child keys | backlogtree.py: each child exists with its link; movecheck.py: the decision reference |
| handover-ready | Refining -> Ready | The PO answers "ready <key>" to "Is this item ready to build?" | PO; the agent may do the move | the contract of handover.md section 2 | handover.md section 3 | readycheck.py exit 0, and the decision reference of the PO |
| B5 | Ready -> Refining | Before the pull: the PO changes a rule, a gap is found, or the ready record is older than the stale limit of the process | PO; the agent may do the move for the stale rule | the reason; for a changed rule the decision of the PO | state Refining; label spec:draft when a rule changes; the decision comment | movecheck.py; specsync.py diff names the changed rules |
| B6 | Ready -> Backlog | The PO parks a ready item ("park <key>") | PO | the decision of the PO | state Backlog; label spec:draft; the decision comment | work-process:move removes spec:ready, so readycheck.py fails until a new handover-ready |
| B7 | Ready -> Removed | The PO removes a ready item ("remove <key> <reason>") | PO | the decision of the PO with a reason | state Removed with the resolution; the decision comment | movecheck.py: the decision reference of the PO with a reason |

Rules:
- An item that left Ready by B5 or B6 comes back only by handover-ready. When no rule changed, the refine pass finds 0 findings and the PO gives one "ready <key>". DESIGN: one door; a second door for "it was ready before" would skip the check on an item that can be old.
- A blocked flag in Refining or Ready is a flag with a comment, not a new state.
- The PO can ask for the draft in the tracker at P1 (a push with spec:draft after the yes of the PO, common.md F5). Else the item is made at P3. Both ways use the same states.
- The tracker item of a new request is made by backlog-push only after the yes of a person to the exact list (common.md F5). For one item, the push summary is part of the P3 message, and "ready <key>" is the yes to both. For a feature with stories, the push question of to-backlog (its gate G4) stays a message of its own.
- Item types: handover-ready applies to story, bug, chore, and spike. A feature or an epic is a parent: it passes steps 1-6, its children pass handover-ready, and the parent itself leaves Refining by the parent transition of the process. A hotfix does not pass this process (handover.md section 5).

## 8. The artefacts, and where each one lives

| Artefact | Place | Written by | Holds |
|----------|-------|------------|-------|
| Flow file | docs/flow/<slug>.md in the repository | the agent (flow) | The request in the words of the requester, the route line, the Grill 1 answers or the skip line, the Know facts, the step log, and the "**Board:**" line until the item exists in the tracker |
| Intent file | docs/backlog/<slug>/intent.md (medium and larger work) | to-backlog | The goal, the decisions, the story map, the first slice |
| The item | A tracker item, or docs/backlog/<key>.md in Files mode | the type skill; backlog-push creates it | Title, type, criteria, the Behaviour spec (story, bug), the "## Checks" table (chore), the question, time box, and decision line (spike), the parent link, the signals (UI work, architecture signal) |
| Status label | A label or tag on the item; the "**Status:**" line in Files mode | only the refine pass | spec:draft or spec:ready |
| Board state | The status field or the board column; the "**Board:**" line in Files mode | only work-process:move | backlog, refining, ready, removed |
| Rank | The order field of the tracker; docs/backlog/order.md in Files mode | the PO | The order of Backlog and of Ready |
| Questions comment | A comment on the item (po-questions.md) | the agent, after the yes of the person to the exact text | All open product questions, the options, the recommended answer |
| Decision comment | A comment on the item, template "decision" | work-process:move | The decision word, the person, the date, the reason, the proof reference |
| "Approved:" line and hand-over comment | In the item, and one comment, template "ready" | work-process:move at handover-ready | handover.md section 3 |
| Decision log | .work-process/decisions.jsonl (git-ignored) | the hook decisionlog.py | Each typed decision word (SOFT, common.md A1) |
| Push log | The push-log.json of backlog-push | backlog-push | Each created item with its key and link |

## 9. What a process sets (and nothing else)

| Number | Meaning | kanban | scrum-ai | scrumban | agile | autonomous |
|--------|---------|--------|----------|----------|-------|------------|
| Refining limit | The most items in Refining | 3 | 5 | 3 | 3 | 3 |
| Ready maximum | No new refinement (B1) starts at or above this level | team members (example: 3) | none: the refinement window is the top N of the PO order | 3 | none | 6 |
| Order point | The Ready level that starts a replenishment (the PO orders the next items for refinement) | none (replenishment by cadence and trigger) | none | 1 | none | none |
| Stale limit | A ready record older than this goes back by B5 | none | none | none | none | 14 working days |

The values are those of the 5 process files before this alignment, except: agile and autonomous had no Refining state, so their limit 3 is new (DESIGN: the value of kanban and scrumban). All are starting values to calibrate at the first review (common.md C5). The order point is from [LAD]: "An order point is an inventory level that triggers a process to order new materials." and "The ready queue also has a kanban limit, and it should be a small limit".
DESIGN: the Ready maximum stops the START of refinement and never the hand-over. Reason: a check on capacity at the hand-over would make the transition differ between processes, and an approved item would wait outside Ready. The cost: Ready can pass its maximum by the items that are in Refining at that moment. The board brief shows the Ready level and its maximum.

## 10. The human stops of this process (format of common.md J1)

| Stop | Step | Person | Sees | Decides | Proof | Applies |
|------|------|--------|------|---------|-------|---------|
| P1 intake and goal | 1-2, B1 (B3, B2) | PO | The route line; the request in at most 10 lines; the duplicate hits; Grill 1 round 1 (at most 5 questions, each with a recommended answer) | "ok", answers, "skip", "route <route>", "park <key>", "remove <key> <reason>" | A1 typed text (SOFT), or A3 the own tracker account | each item; not a hotfix |
| P2 open questions | 4, 6 | PO | One message with all open product questions, the options, and a recommended answer for each | answers, or "ok" | A1 (SOFT), or A3 as a comment of the own account | only when a question is open |
| P3 ready (the hand-over) | 7, handover-ready (B4, B2) | PO | The exact text or the changes; the readycheck.py result; the signals; the push summary when the item is new | "ready <key>", "change <text>", "split <key>", "park <key>", "remove <key> <reason>" | The strongest source of the project (common.md A7): A3 HARD with a Jira condition or a bot account; A2 HARD in Files mode with a protected default branch and in autonomous (the intake pull request); else A1 SOFT | each story, bug, chore, and spike |

Count (common.md J3): 2 stops per item (P1, P3), plus P2 with an open question. No batched stop is in this process. The agent never writes "Approved:" from its own words (common.md A6). No answer means that nothing moves (common.md A8).

## 11. The checks

| Check | Runs when | Fails when | Strength |
|-------|-----------|-----------|----------|
| specsync.py check | step 5, 6, and inside readycheck.py | the Behaviour spec has an error (story, bug) | HARD as a script result; the move guard makes it a block on a tracker write |
| backlogcheck.py | step 5, 6, and inside readycheck.py | a part of the item is missing, or the item has more than 8 criteria or 7 rules | the same |
| backlogtree.py tree and similar | before a push; at a split | the tree has an error; a child has no link; a duplicate has no action | the same |
| readycheck.py <key> | handover-ready, and again at the pull of each process | a line of the contract of handover.md is false | SOFT as a lock where the move guard is off or the move is made in the web UI (common.md B7); the daily reconcile of work-process:board finds such a move. HARD in Files mode with boardcheck.py as a required CI check, and in autonomous with intakecheck.py as a required check on the intake pull request |
| movecheck.py | each move | the transition does not exist, the limit of Refining is reached, or the decision reference is missing | a guard against agent mistakes (common.md B7, B8) |
| The decision of the PO | P1, P2, P3 | no record of the person | common.md A1-A4, A7 |

## 12. Sources (each read on 2026-12-19, unless a note says so)

| Id | Source | Version or date | Quote used (at most 25 words) or section |
|----|--------|-----------------|------------------------------------------|
| SG20 | Ken Schwaber, Jeff Sutherland, The Scrum Guide. https://scrumguides.org/scrum-guide.html | November 2020 (current) | "Product Backlog items that can be Done by the Scrum Team within one Sprint are deemed ready for selection"; "This is an ongoing activity to add details, such as a description, order, and size."; "The Developers who will be doing the work are responsible for the sizing."; "The Product Owner is one person, not a committee."; "The Product Owner may do the above work or may delegate the responsibility to others." |
| SG17 | The Scrum Guide. https://scrumguides.org/docs/scrumguide/v2017/2017-Scrum-Guide-US.pdf | November 2017 (OLD: replaced by the 2020 guide) | "Refinement usually consumes no more than 10% of the capacity of the Development Team." |
| KU21 | Kanban University, The Official Guide to the Kanban Method. Local copy processes/kanban/dl/ku.pdf; link in kanban process.json source S2 | v2.1, November 2026 | Glossary "Replenishment": "reviewing the requested work items that fulfill the “ready for delivery” criteria and selecting the ones to be pulled into the system"; glossary "Commitment Point": "The point at which the decision is made to start activities to deliver a work item."; glossary "Options": "They are managed in the upstream part of the Kanban system." |
| LAD | Corey Ladas, Scrumban (reprint of the 2008 essay, Agile Alliance). https://www.agilealliance.org/glossary/scrumban/ | text of 2008; page without a date | "The ready queue also has a kanban limit, and it should be a small limit"; "An order point is an inventory level that triggers a process to order new materials." |
| AA3 | Agile Alliance, glossary "Three Amigos". https://agilealliance.org/glossary/three-amigos/ | no date on the page | "Three amigos refer to the primary perspectives to examine an increment of work before, during, and after development."; "Limiting three amigo discussions to only three people." |
| DIN | George Dinwiddie, "If you don't automate acceptance tests?". https://blog.gdinwiddie.com/2009/06/17/if-you-dont-automate-acceptance-tests/ | 2009-06-17 | "these three amigos (to borrow a term from my friends at Nationwide)" |
| WYN | Matt Wynne, Introducing Example Mapping. https://cucumber.io/blog/bdd/example-mapping-introduction/ | 2015-12-08 | "The bare minimum is your three amigos: a developer, a tester and a product person."; "A small group of amigos should be able to map out a well-understood, well-sized story in about 25 minutes." |
| CUC | Cucumber documentation, Discovery workshop. https://cucumber.io/docs/bdd/discovery-workshop/ | page updated 2026-12-19 | "As late as possible before development on a new User Story begins, in order to prevent details from being lost."; "A good rule-of-thumb is 3-6 people, but at a bare minimum your Three Amigos should be present" |
| AADOR | Agile Alliance, glossary "Definition of Ready". https://agilealliance.org/glossary/definition-of-ready/ | no date on the page | "the team makes explicit and visible the criteria (generally based on the INVEST matrix)"; "avoids beginning work on features that do not have clearly defined completion criteria" |
| MIT | Ian Mitchell, Walking Through a Definition of Ready (Scrum.org blog). https://www.scrum.org/resources/blog/walking-through-definition-ready | 2017-08-24 | "In practice, this standard is often referred to as a “Definition of Ready”." |
| COHN | Mountain Goat Software (Mike Cohn; the page has no byline), The Dangers of a Definition of Ready. https://www.mountaingoatsoftware.com/blog/the-dangers-of-a-definition-of-ready | last updated 2023-06-28 | "the definition of ready becomes a huge step towards a sequential, stage-gate approach."; "Favor guidelines rather than rules on your Definition of Ready" |
| WAKE | Bill Wake, INVEST in Good Stories, and SMART Tasks. https://xp123.com/invest-in-good-stories-and-smart-tasks/ | 2003-08-17 | "I developed the INVEST acronym, and wrote this article in April and August, 2003." |
| DORA-SB | DORA (Google Cloud), capability "Working in small batches". https://dora.dev/capabilities/working-in-small-batches/ | page updated 2025-12-08 | "Any batch of code that takes longer than a week to complete and check is too big." The page gives no sample size. |
| KG25 | John Coleman, Daniel Vacanti, and others, The Kanban Guide. https://kanbanguides.org/english/ | v2025.5, May 2025 | "should start work on an item (pull or select) only when there is a clear signal that there is capacity" |
| JIRA | Atlassian Support, What is a workflow status? https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/ | no date on the page | "All statuses, even custom statuses you create yourself, must belong to one of three status categories" |
| ADO-S | Microsoft Learn, Manage Scrum process work item types and workflow. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/scrum-process-workflow | updated 2026-11-03 | "Approved: The item is defined enough for the team to estimate and prepare for sprint planning."; "Committed: The team agrees to deliver the item in the sprint." |
| ADO-W | Microsoft Learn, How workflow category states are used in Azure Boards backlogs and boards. https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories | updated 2026-11-03 | Table of states per category: "New (Bug, Epic, Feature, Product backlog item); Approved" under Proposed; "Committed" under In Progress; Agile process: "New, Active, Resolved, and Closed" |
| ADO-C | Microsoft Learn, Manage columns on your board. https://learn.microsoft.com/en-us/azure/devops/boards/boards/add-columns | updated 2026-11-03 | "Map each workflow state to a column. Unmapped states don't appear on the board." |
| GH | GitHub Docs, About single select fields. https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields/about-single-select-fields | no date on the page | "You can create single select fields with multiple options" |
| GL | GitLab Docs, Status (work items). https://docs.gitlab.com/user/work_items/status/ | introduced in GitLab 18.2 | "Tier: Premium, Ultimate"; "Custom statuses are statuses that you define for a top-level group." |
| REPO | Files of this repository: shared/refine.md; shared/po-questions.md; plugins/product-flow/skills/backlog-push/SKILL.md; plugins/product-flow/skills/to-backlog/SKILL.md; plugins/dev-flow/skills/build/references/ticket.md; plugins/dev-team/skills/story-intake/SKILL.md | working tree of 2026-12-19 (commit 5cd3600) | The sections named in the text |
| REPO-PLAN | round2/plans/plan-final-v2.md (section 4) and round2/plans/plan-v3-grill.md (sections 1, 2) in the internal work folder | 2026-12-19 | The sections named in the text |

## 13. UNVERIFIED (nothing in this file builds on these)

- UNVERIFIED: Linear has the status types triage, backlog, unstarted, started, completed, and canceled, and a team can add a status inside a type. The Linear documentation pages for workflows gave HTTP 404 on 2026-12-19. The Linear column of section 4.1 copies the tracker_map of the kanban and scrum-ai process files (their source S9); an admin must check it at setup.
- UNVERIFIED: on the GitLab Free tier, a label with a board list can stand in for a custom status. The GitLab status page was read; the label and board pages were not read again.
- UNVERIFIED: a Definition of Ready raises the delivery rate of a team (the "ready-ready" claim of Jakobsen and Sutherland, 2009). The paper was not found on 2026-12-19, so this file gives no number for the benefit of a ready check.
- UNVERIFIED: the study and the sample size behind the one-week line of [DORA-SB]. The capability page names no sample.

## 14. What this needs in the plugins (for plugin-changes.md; not done here)

1. readycheck.py (new, in plugins/work-process/shared/): the contract of handover.md section 2, one exit code, the same script for the hand-over and for each pull.
2. refine (shared/refine.md): the reviewer gets the development lens of section 5; the option backlog.amigos = people writes the "amigo review" comment.
3. backlog-push: for one item, the summary of step 5 can ride in the P3 message; the push sets the board state from .claude/process.json.
4. work-process:move: the comment templates "decision" and "ready"; the removal of spec:ready at B5 with a changed rule and at B6.
5. flow (planned): the "**Board:** backlog" line in the flow file at intake; Grill 1 round 1 in the route message.
