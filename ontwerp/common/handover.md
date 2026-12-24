# The hand-over "Ready for development" (one transition for all 5 work processes)

Date: 2026-12-19. Status: design (work folder, no repository change). Scope: kanban, scrum-ai, scrumban, agile, autonomous.
Owner rule (2026-12-19): "the hand-over moment of an item that is ready, to development, must have the same transition (in every process)."
This file defines that transition. backlog-process.md brings an item to it. Each process.md starts after it. A change that follows this file has the mark "ALIGN: handover". The strength marks and the source ids are those of backlog-process.md section 12; this file adds the sources of section 10.

## 1. The transition

| Part | Value (the same in each process.json) |
|------|----------------------------------------|
| Id | handover-ready |
| Name | Ready for development |
| From -> To | Refining -> Ready (state ids refining and ready) |
| Item types | story, bug, chore, spike |
| Trigger | The PO answers "ready <key>" to the question "Is this item ready to build?" |
| Who decides | The product owner (role id po), or the named deputy (common.md A10). Never an agent, and never the business analyst who made the item. |
| Who moves | work-process:move, after the decision. The move needs no second yes (common.md F2). |
| Human stop | P3 (section 7) |
| Hard check | readycheck.py <key> exit 0, and the decision reference of the PO |
| Capacity | Not checked. Ready has no limit on entry (backlog-process.md section 9). |

There is one door into Ready for an item that was not ready before. (The reverse of a pull, for example a not-started item at the end of a Sprint, puts an item back in Ready without a new approval; that is not a hand-over.) These older doors are gone: a push of a small item from Intake into Ready in one transition (scrum-ai T4b), an approved item that waits in Backlog because Ready is full (scrumban T2b and T33), and a ready approval that is also the commitment (kanban T2) or the dispatch permit (autonomous T1). Section 6 says where the commitment and the permit are now.

## 2. The contract: what must be true

Each line is checked by readycheck.py, except H7, which is the record of a person.

| Line | Must be true | Check | Who makes it true |
|------|--------------|-------|-------------------|
| H1 | The form of the type is complete. Story and bug: acceptance criteria and a Behaviour spec. Chore: a "## Checks" table with at least 1 check, and the result in one sentence. Spike: a question, a time box, and a decision line. | specsync.py check 0 errors (--kind bug for a bug); the table or the 3 spike lines exist | the agent (BA hat), with the type skill |
| H2 | The parts and the size are correct: at most 8 criteria and 7 rules. | backlogcheck.py 0 errors | the agent; the PO approves a split (B4) |
| H3 | No question is open. | no open product question on the item; each answer is in the criteria or the spec | the PO answers (P2); the agent writes |
| H4 | The item exists, with a key, its type, the parent link of a child, a rank, and a class of service (default: standard). | the fields are read from the tracker, or from docs/backlog/<key>.md | backlog-push after the yes of the PO; the PO orders |
| H5 | The route is story, bug, chore, or spike. | the route line of the flow file | flowroute (planned), confirmed at P1 |
| H6 | The signals are on the item: "UI work: yes or no" and "Architecture signal: yes or no". | both lines exist | the agent, from the route line and the reviewer |
| H7 | The PO approved the exact text: "ready <key>" as the answer to a message of its own, after the refine questions. | the decision reference: common.md A1, A2, or A3, the strongest that the project has | the PO |
| H8 | The label is spec:ready, set by the refine pass after H7. The hand-over comment has the fingerprint of the Behaviour spec at the approval. | the label; the fingerprint equals specsync.py of the item text | the refine pass; work-process:move |

Sources of the contract. H1, H2, H3, H7, H8 (label): REPO shared/refine.md section "Ready" ("No question is open."; "specsync.py check shows 0 errors"; "backlogcheck.py shows 0 errors"; "The PO approved the exact text."; "Only this pass sets spec:ready.") and step 6 ("ask it in a message of its own"). H1 for chore and spike: the 5 process files before this alignment (the ready check per type of scrum-ai T4, scrumban T3, agile T1, kanban T2, autonomous T1), which agree. H2 numbers: REPO-PLAN plan-final-v2.md section 4. H4: REPO backlog-push SKILL.md steps 5-7. H6: REPO ticket.md step 6 ("An item with UI work but no approved design is a product question") and common.md J3 (P6 with UI work, P7 with an architecture signal). H8 fingerprint: REPO story-intake SKILL.md step 4 writes the fingerprints at the start of a build; DESIGN: the hand-over writes one too, so a change between Ready and the pull shows at the pull.

What the contract does NOT ask (DESIGN, from the critique in backlog-process.md section 6): an estimate in points, a UX design, a technical design, a named developer, a Sprint or an iteration, or "all dependencies solved". A dependency is a link on the item; an item that waits for another item is Ready with the blocked flag, and the pull skips it.

## 3. What the transition writes, and what the developer receives

The transition writes (the same in each process):
1. The label spec:ready (the refine pass), and "**Status:** spec:ready" in an item file.
2. The line in the item: "Approved: <name> (PO, <date>, <proof reference>)". The agent copies it from the record and never writes it from its own words (common.md A6). A deputy: "Approved: <deputy> for <PO> (...)".
3. The board state Ready (the tracker value of backlog-process.md section 4.1).
4. One comment, template "ready":

       Ready for development: <key> <title>
       Approved: <name> (PO, <date>, <proof reference>)
       Type: <story | bug | chore | spike>   Class: <standard | fixed date <date> | intangible>   Parent: <key or none>
       Spec: <n> criteria, <m> rules, fingerprint <hash>   (chore: <n> checks; spike: time box <n> days)
       Signals: UI work <yes | no>; architecture signal <yes | no>; other: <data, security, none>
       Decisions: <links to the PO decisions that the item uses>
       Context: <flow file path>; <intent file path or none>
       Not decided yet (for development): technical approach (Grill 2), UX design when UI work is yes, the plan
       Way back: "return <key> <reason>" (handover.md section 4)

5. The decision line in the decision log (SOFT), and the move line of common.md G6.

The developer receives, by reading the item and its links (REPO ticket.md steps 2, 4, 5; REPO story-intake SKILL.md steps 3, 4):
- the item with its criteria and its Behaviour spec (or Checks table, or spike question), the status spec:ready, and the "Approved:" line;
- the hand-over comment;
- the parent and the linked items one level deep;
- the PO decisions on the item (comments and decision records);
- the flow file with the request, the Grill 1 answers, and the Know facts; the intent file for larger work.

The first acts of development are the same in each process after its pull: read the ticket (ticket.md), copy the spec with specsync.py and write the baseline fingerprints (story-intake), compare them with the fingerprint of the hand-over comment, then Grill 2 and the plan gate (stop P5). A difference between the 2 fingerprints means that the item changed after the approval: the build stops and the item goes back (section 4).

## 4. When development finds a gap: the way back

One rule for all 5 processes. The owner of a product decision is the PO; the developer never changes a rule (REPO po-questions.md: "One question has one owner").

| Case | What happens | Move | Who |
|------|--------------|------|-----|
| A. A question, and the answer changes no rule (a word, a value that a decision already gives) | The agent searches the decisions first. Else one questions comment to the PO (po-questions.md). The item keeps its state and gets the blocked flag "waiting for PO". The work on other rules goes on. The answer goes into "Decisions" of the item. | none | the developer asks; the PO answers (stop P2) |
| B. The answer changes a rule, a rule is missing, or the spec is wrong | "return <key> <reason>". The item goes to Refining. The refine pass changes the item, and the PO approves again by handover-ready. | the way-back transition of the process, to Refining | the developer returns (a decision word of stop P5 or P9); the PO approves (P3) |
| C. The item is too big (more than one story; over the size limit of the process) | The same as B. In Refining the PO approves the split (B4); each child starts in Backlog. The work that exists stays on its branch, and a child names it. | the way-back transition, then B4 | the developer returns; the PO splits |
| D. The gap is found before the pull (the item is in Ready) | The item goes back by B5. | B5 | the PO, or the developer who reads it at planning |
| E. A defect of other code is found | Not a way back: "in this run or a new item?" (common.md L2). | none | the developer |

The way-back transition keeps its own id in each process, because its start state is a state of delivery. Its other parts are the same in each process.json (field "handback": true):

| Part | Value |
|------|-------|
| To | Refining (never Backlog, and never straight to Ready) |
| Trigger | Development finds a gap that changes a rule, or finds the item too big: "return <key> <reason>" |
| Requires | "return <key> <reason>" of the developer (autonomous: the written reason of the run); the product part is a question to the PO by po-questions.md; the branch and the work folder stay; the work-in-progress place is free; the age is not reset; a return enters Refining also over its limit; no new B1 until Refining is under its limit again |
| Writes | state Refining; spec:draft only when a rule must change; the return comment with the reason, the open questions, and the state of the work (branch, pull request link, run.md step) |
| Check | work-process:move: the decision reference of the return; specsync.py diff names the changed rules and move removes spec:ready when a rule changes; the way into Ready is handover-ready again |
| After it | handover-ready again (stop P3: the PO sees the changed rules by specsync.py diff, or "no rule changed"), then the pull of the process again |

| Process | Way-back transitions (own ids) |
|---------|-------------------------------|
| kanban | T31 (Next -> Refining), T32 (In progress -> Refining) |
| scrum-ai | T15 (In Progress -> Refining) |
| scrumban | T14 (Design -> Refining), T18 (Build -> Refining) |
| agile | T14 (In progress -> Refining) |
| autonomous | T10 (Building -> Refining), T16 (Verifying -> Refining), T21 and T23 (Awaiting Go -> Refining) |

DESIGN notes. (1) The 5 files gave 3 answers to "where does a returned item go" (Refining; Backlog in agile; Intake in autonomous) and 2 answers to "what when Refining is full" (wait with a flag in kanban; enter over the limit in scrumban). Now: always Refining, also over its limit, and no new refinement starts until Refining is under its limit. Reason: the PO must see a returned item where the PO works, and a returned item that waits in a delivery state hides work in progress. (2) A stop of a started item by the PO ("park", "remove") is not a way back: it stays a transition of the process (stop P14). (3) In autonomous a return has no developer: the run writes the reason, and the item waits in Refining for the person of the intake; this is the only place where that process waits for a person between intake and Go, and it is a new intake act.

## 5. The one exception: expedite (hotfix)

A hotfix does not pass Refining and Ready. Production is harmed now, so the incident owner decides, not the PO (common.md L3; stop P12).

| Part | Value (the same in the 4 team processes; field "handover": "expedite") |
|------|--------------------------------------------------------------------------|
| From -> To | Backlog -> the first build state of the process |
| Trigger | "expedite <key>" of the incident owner |
| Contract | The hotfix form of product-flow:bug-item: the one rule that is broken, what happens now, what must happen. speclock on that one rule. No Grill, no refine rounds. |
| Limit | At most 1 hotfix in process; a second one only with "expedite <key> over <first key>" (common.md L3) |
| After | The PO is told. A rule that the hotfix changed goes to the PO as a questions comment after the fix. |

| Process | Expedite transition |
|---------|---------------------|
| kanban | T15 (Backlog -> In progress) |
| scrum-ai | T19 (Backlog -> In Progress) |
| scrumban | T30 (Backlog -> Build) |
| agile | T20 (Backlog -> In progress) |
| autonomous | none: T2 hands a hotfix over to the team process of the project (common.md K1) |

## 6. After the hand-over: how each process pulls (this part differs)

The hand-over ends at Ready. The pull is the first step of each process. Each pull runs readycheck.py again (the item can be days old) and then its own checks.

| Process | Pull | Transitions (own ids) | Who decides | Own checks at the pull | Commitment point (start of cycle time, common.md C8) | Human stop |
|---------|------|-----------------------|-------------|------------------------|---------------------------------------------------|------------|
| kanban | Replenishment (by cadence and on a trigger) selects ready items into Next; then a member pulls on capacity | T2 Ready -> Next (commit), T6 Next -> In progress | the SRM (PO hat) commits; a member pulls | class of service; Next below its limit; pull order; team limit of In progress | entry into Next (before: entry into Ready) | P4 batched (commit); the pull is "/flow <key>" |
| scrum-ai | Sprint Planning selects ready items for the Sprint Goal; an item can be added in the Sprint | T8 and T8b Ready -> Sprint Backlog, T9 Sprint Backlog -> In Progress | the Developers select, with the PO | Sprint Goal on record; the "Size:" line of a Developer; the previous Sprint record | first In Progress | P4 batched (Sprint Planning) |
| scrumban | A developer pulls the top ready item on demand; when Ready falls to the order point, the PO orders the next items for refinement (B1) | T10 Ready -> Design | the developer who pulls; the PO orders Ready | Design below its limit; the total cap; pull order | the pull into Design | none per pull ("/flow <key>" is the act); P4 only at the order point |
| agile | Iteration planning puts ready items in the iteration (a field); a Developer pulls | planning event E1 (iteration field), T4 Ready -> In progress | the PO orders, the Developers select | the item is in the current iteration; In progress below its limit | first In progress | P4 batched (iteration planning) |
| autonomous | Dispatch: a job pulls the top eligible ready item when a slot is free | T6 Ready -> Building; T2b Ready -> Handed over when the item is not eligible | no person at the pull. The person gave the permit at intake: the intake record (limits, "eligible: yes") in the intake pull request that the PO approved (stop A1) | eligible; the intake record is merged; budget and caps; the kill switch; the change fail rate | Building | none (A1 covers it) |

Sources. Kanban: [KU21] Replenishment is "reviewing the requested work items that fulfill the “ready for delivery” criteria and selecting the ones to be pulled into the system", and the Commitment Point is "The point at which the decision is made to start activities to deliver a work item." So the ready criteria come first and the commitment is a later act. [KG25] "should start work on an item (pull or select) only when there is a clear signal that there is capacity". Scrum: [SG20] "Through discussion with the Product Owner, the Developers select items from the Product Backlog" and "The Sprint Backlog is a plan by and for the Developers." Azure Boards has the same 2 steps as states: [ADO-S] "Approved: The item is defined enough for the team to estimate and prepare for sprint planning." and "Committed: The team agrees to deliver the item in the sprint." Scrumban: [LAD] "An order point is an inventory level that triggers a process to order new materials." Autonomous: the owner rule (a person only at the intake and at the last check).

Changes in the processes that this causes:
- kanban gets one state more, Next (id committed), between Ready and In progress. Before, Ready was both "refined and approved" and "committed", and an approved item waited in Refining for the replenishment. Now Ready means the same as in the other 4 processes, and Next holds the commitment and the limit.
- scrumban loses T2b and T33: an approved item is always in Ready. The Ready limit of 3 becomes the Ready maximum for the start of refinement.
- agile gets the state Refining (before: "refine in Backlog").
- autonomous gets Backlog and Refining in place of Intake. The intake sitting of the person stays one sitting: P1, P2 when needed, P3, and the approval of the intake pull request. That approval is the proof of P3 (A2, HARD) and the permit for the dispatch.
- An item of an autonomous project that is not eligible stays a normal ready item, and the team process of the project pulls it (T2b). No second approval is needed: the contract is the same (this replaces the special entry of common.md K3 for such items).

## 7. The person at the hand-over (stop P3)

| | |
|---|---|
| Who | The PO: the one named person of the project (kanban names this person SRM; autonomous names this person requester), or the deputy. In mode "one" it is the person in the session. |
| Sees | One message of its own: the exact item text, or the changes since the last version; the result of readycheck.py (each line of section 2 with pass or the reason); the signals; for a new item the push summary (system, project, type, parent, duplicates). At most 25 lines plus the item text. |
| Decides | "ready <key>" (approve and hand over) / "change <text>" (not approved; back to refine step 5) / "split <key>" (B4) / "park <key>" (B2) / "remove <key> <reason>" (B4) |
| Does not decide | The technical approach, the plan, the order of the work inside development, who builds it. |
| Proof | The strongest source that the project has (common.md A7). Jira with a condition on the transition into Ready for the PO group: A3 HARD. A bot account for agent writes plus actorcheck.py: A3 HARD (it proves who wrote). Files mode with a protected default branch, and autonomous: the approval of the pull request that holds the item: A2 HARD. Else the typed line in the session: A1 SOFT; the later stops P10 and P11 of the process are then the HARD proofs. |
| No answer | Nothing moves. The item stays in Refining; the board brief lists it under "waits for a person" after 1 working day (common.md A8, A10). |
| Count | 1 act per item. For a feature with stories: one message can hold the children, and the PO answers "ready <key> <key> ...". |

## 8. Hand-over between sessions, people, and processes

- Between sessions of one person, or between a PO session and a developer session: the item and the comment of section 3 are the whole hand-over. The flow file has the line "Next: the developer runs /flow <key>" (common.md K8). Nothing is said only in a chat.
- Between an autonomous project and its team process: Ready is the shared point. An eligible item is pulled by the dispatch; each other ready item is pulled by the team process. The stops that the team process owes after that are those of common.md K4.
- A project that changes its process (common.md K7): Backlog, Refining, and Ready need no mapping, because they are the same.

## 9. The transition in process.json (the same text in the 5 files)

    {
     "id": "handover-ready",
     "name": "Ready for development",
     "from": "refining",
     "to": "ready",
     "item_types": [
      "story",
      "bug",
      "chore",
      "spike"
     ],
     "trigger": "The PO answers \"ready <key>\" to the question \"Is this item ready to build?\"",
     "by_role": "po",
     "agent_may_do": true,
     "requires": [
      "H1 type form: story and bug have acceptance criteria and a Behaviour spec with specsync.py check 0 errors (--kind bug for a bug); chore has a \"## Checks\" table with at least 1 check and the result in one sentence; spike has a question, a time box, and a decision line",
      "H2 size and parts: backlogcheck.py 0 errors (at most 8 criteria and 7 rules; a larger item is split by B4, not handed over)",
      "H3 no open question: each product question on the item has an answer of the PO, written into the criteria or the spec",
      "H4 the item exists in the tracker or as docs/backlog/<key>.md, with its key, its type, the parent link of a child, a rank in the PO order, and a class of service (default standard; fixed date with a due date)",
      "H5 the route is story, bug, chore, or spike (a feature or an epic hands over its children; a hotfix uses the expedite exception)",
      "H6 the signals are on the item: \"UI work: yes or no\" and \"Architecture signal: yes or no\" (the designs are made after the hand-over)",
      "H7 the PO (or the named deputy) answered \"ready <key>\" to \"Is this item ready to build?\", asked in a message of its own after the refine questions; the record is the strongest proof source of the project (common.md A1-A3, A7)",
      "H8 the label spec:ready was set by the refine pass after H7, and the fingerprint of the Behaviour spec at the approval is in the hand-over comment"
     ],
     "writes": [
      {
       "artifact": "bl_spec_label",
       "what": "spec:ready (by the refine pass)"
      },
      {
       "artifact": "bl_item",
       "what": "the item, created by backlog-push when it is new"
      },
      {
       "artifact": "bl_handover",
       "what": "\"Approved: <name> (<role>, <date>, <proof reference>)\" and the comment \"Ready for development\" with the spec fingerprint, the signals, and the links"
      },
      {
       "artifact": "bl_state",
       "what": "state Ready"
      },
      {
       "artifact": "bl_decision",
       "what": "decision \"ready <key>\" with its proof reference"
      }
     ],
     "hard_check": {
      "check": "readycheck.py <key> exit 0 (H1-H6, H8), and movecheck.py --to ready finds the decision reference of the PO (H7). No capacity check: Ready has no limit on entry. The same check runs again at the pull of each process",
      "where": "script"
     },
     "common_stop": "P3",
     "common": "backlog-process",
     "align": "ALIGN: handover"
    }

processcheck.py finds the 5 copies equal when their JSON text is equal; the alignment of 2026-12-19 wrote them from one source and compared them (see each test-report.md, section "ALIGN: handover").

## 10. Sources added by this file (read on 2026-12-19)

| Id | Source | Version or date | Quote or section |
|----|--------|-----------------|------------------|
| KU21, KG25, SG20, LAD, ADO-S | as in backlog-process.md section 12 | | the quotes of section 6 |
| SG20 | The Scrum Guide. https://scrumguides.org/scrum-guide.html | November 2020 | "Through discussion with the Product Owner, the Developers select items from the Product Backlog"; "The Sprint Backlog is a plan by and for the Developers." |
| REPO | shared/refine.md ("Ready", step 6); shared/po-questions.md ("One question has one owner"; "What to do" steps 1-5); plugins/dev-flow/skills/build/references/ticket.md (steps 2, 4, 5, 6); plugins/dev-team/skills/story-intake/SKILL.md (steps 3, 4); plugins/product-flow/skills/backlog-push/SKILL.md (steps 5-7) | working tree of 2026-12-19 (commit 5cd3600) | as named |
| PROC | The 5 process.json files before this alignment (the .pre-handover.bak copies in each process folder) | 2026-12-19 | kanban T2, T31, T32; scrum-ai T4, T4b, T15; scrumban T2, T2b, T3, T14, T18, T33; agile T1, T14; autonomous T1, T8, T10 |

## 11. UNVERIFIED and open points

- UNVERIFIED: that a Jira condition can limit one transition to a group. This file takes it from common.md A3 and the scrum-ai process file (its source S23); it was not read again.
- OPEN (owner decision; recommended answer first): 1. Kanban gets the state Next. Recommended: yes (reason: section 6). The other choice is a "committed" label inside Ready, which saves a column and hides the commitment point. 2. The fingerprint in the hand-over comment (H8) needs a small change of specsync.py or readycheck.py. Recommended: yes. 3. A returned item enters Refining over its limit. Recommended: yes.

## 12. What other files must change after this alignment (not done here)

| File | Place | Change |
|------|-------|--------|
| common.md | C8 | kanban: the start of cycle time is the entry into Next (before: entry into Ready) |
| common.md | I3 | the rows Backlog, Refining, Ready are the same ids in the 5 processes (backlog, refining, ready); kanban has Next after Ready; autonomous and scrum-ai have no state Intake |
| common.md | K3, K4 | an item that leaves autonomous as "not eligible" enters the team process in Ready (T2b), with no new P3; the entry at the start state stays for a hand-over from Backlog (T2) |
| common.md | G8, L6 | readycheck.py holds the contract H1-H8; the comment templates "decision" and "ready" are shared |
| comparison.md | rows "States (board)", "Commitment point", "WIP", "Human stops" | the shared front; kanban 9 states with Next; agile 8 states; autonomous 11 states |
| setup/setup-wizard.md | the questions on the board states, and the check table | 3 shared states; the 4 numbers of backlog-process.md section 9; the keys backlog.mode and backlog.amigos |
| diagrams/*.md and *.html, review/werkprocessen-review.md | the boards and the state diagrams | they show the fronts before the alignment |
| each process.md | layers 1 to 4, prose | Layer 0 and the tables of 2.2, 3.1, and 3.3 are aligned; other sentences can still use the old words (kanban "Ready" for a committed item; "Intake" as a state in scrum-ai and autonomous) |
