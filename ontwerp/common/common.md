# Common core of the work processes (kanban, scrum-ai, scrumban, agile, autonomous)

Date: 2026-12-19. Author: consistency editor (work folder, no repository change). Status: the reference for the 5 process.md files, the 5 process.json files, and setup-wizard.md.
Precedence: an owner rule, then the /flow plan, then this file, then setup-wizard.md, then a process.md. A process may be stricter than a rule of this file. It may not give a different answer to the same question. A change in a process file that follows a rule of this file has the mark "ALIGN: <rule id>". ALIGN: handover (2026-12-19): the front of each process (Backlog, Refining, Ready for development, the one transition handover-ready, and the way back) is defined in backlog-process.md and handover.md (same folder), after the owner rule "the same transition in every process"; rules C8, D3, G8, H, I3, I5, K2-K4, and L6 of this file follow them.

Source ids. [OWNER] = owner rule of 2026-12-19 (human in the loop; autonomous = a person only at intake and at the last check). [PLAN n] = round2/plans/plan-final-v2.md section n ("rev" = its revision table). [GRILL n] = round2/plans/plan-v3-grill.md. [WIZ n] = processes/setup/setup-wizard.md section n (C1-C28 = its check table 2.5, V1-V13 = its proofs 3.3, P1-P15, A1, A2, W1, W2 = its stop table 2.8). [K n], [SCR n], [SB n], [AG n], [AU n] = process.md of kanban, scrum-ai, scrumban, agile, autonomous. [RA n], [RB n] = setup research A and B, quoted through [WIZ]; this editor did not open them again. DESIGN: <reason> = a decision of this file without a source.

Strength words [WIZ header]. HARD = the harness or a server refuses the action, and the agent cannot change that in the session. SOFT = context, a skill step, or a record that the agent can reach. DISPLAY = shows only. A report names a check HARD only after its live proof [WIZ 3.3].

## A. Proof of a human decision

A named person makes each decision. An agent prepares, does, and checks [OWNER]. The table has the 4 sources of proof. It is the same in each process.

| Id | Source | Strength | Conditions and limits | Use |
|---|---|---|---|---|
| A1 | Text that the person typed in the main session, recorded by the UserPromptSubmit hook decisionlog.py in .work-process/decisions.jsonl | SOFT in all 5 processes | The harness gives the prompt to the hook, so the model cannot make a prompt. But the hook also fires on a /loop tick, a background agent report, and a message of another session, and its input has no origin field and no user field. The file is local, git-ignored, and in reach of Bash [WIZ C2; RA 1.2, 1.9; SCR 2.6; SB 2.9; AG 2.6; AU 2.6] | Audit record, and a guard against agent mistakes: movecheck.py can ask for a fresh matching line before an agent move. Never the only proof where A2 or A3 exists |
| A2 | Approval on the git host by a person who is not the author and not the last pusher: a pull request review, or the approval of a deployment environment | HARD, when all conditions hold. SOFT until then | (1) Setup read the rule back through the host API [WIZ V7, V9]. (2) The dry-run pull request showed that the author cannot approve [WIZ V8; AG Q5]. (3) The agent pushes under an identity that cannot be the approver, has no merge right, and is not on the bypass list. (4) The check source is pinned to the CI app [WIZ 3.2]. (5) Environment: the read-back shows required reviewers | P10 merge review, P11 Go (environment), A1 intake approval (act H4), A2 Go; P4 and P13 when the record merges by a pull request |
| A3 | A tracker transition or comment by the own account of the person | HARD only in 2 cases. SOFT in all other cases | Case 1: the server limits the transition to the person or the group (a Jira condition or validator), and the person makes the move [SCR 2.6; AG 2.6]. Case 2: agents write with a separate bot account and hold no token of a person, and actorcheck.py reads the actor through the API; this proves who wrote, it does not block a move [SB 2.9; AU 2.6]. Without one of the cases the agent can be the actor, because its tracker tools use the token of the person [K 2.6] | Offered: P3 on Jira; own-account answers of the PO; the stop right of autonomous |
| A4 | An AskUserQuestion answer | SOFT | The model selects to ask. With askUserQuestionTimeout an open question closes and Claude continues. A PreToolUse hook can give the answers. A subagent cannot ask [WIZ 2.6; K 2.6; SCR 2.6] | To show choices only. Setup reads askUserQuestionTimeout and warns; it cannot clear it |

Rules:
- A5. A permission ask rule is a human gate, not a proof source: it is HARD in an interactive session and a denial in an unattended run, but it keeps no record of who answered [WIZ C4, C18; K 2.6 row e]. Use: deploy commands, guardrail files.
- A6. The agent never writes "Approved:", "Accepted:", "Go:", or "Verdict:" from its own words. It copies the line from an A2 or A3 record with the link, or from a decision log line with its reference. The line names the source: "Go: Ben (2026-12-19, <host link>)" or "Approved: Dia (designer, 2026-12-19, log 2026-12-19T10:02)" [PLAN 5 gates; SCR 2.6; AG 2.6].
- A7. Each decision uses the strongest source that the project has. The stops in the session of the developer (P5, P8, P9) stay SOFT, because P10 and P11 follow them [SB 2.9; SCR 2.7].
- A8. No answer means that nothing moves. A closed or timed-out question is no answer. A run without a person stops at the next stop, writes the evidence package of that stop to run.md, and the board brief lists the item under "waits for a person" [SCR 2.7; AG 2.7; SB 2.9].
- A9. Answer sheet: in an unattended run, a build answer sheet counts only as the answer of P5 (the plan and the locks that P5 approves), and only when the named developer committed the sheet for that item key before the run (git author = that developer). It never answers P3, P8, P9, P10, P11, or a PO stop. The run never pulls an item and never opens a pull request without a typed line of a person [K 2.5 H4; AG 2.7]. DESIGN: the same rule in each team process; autonomous has its own limits [AU 2.8].
- A10. Deputy: setup names one deputy for the PO, the reviewer (or a second reviewer), the release approver, and the incident owner. A record of a deputy says "by <deputy> for <role>". Without a deputy the item waits in its state with the blocked flag "waiting for <role>", and the board brief names each item that waits for a person for more than 1 working day [K 2.6; SCR 1; SB 1; AG 2.7; AU A2]. DESIGN: one rule; the 5 files had 5 forms.

## B. Hook rules

- B1. Fail open is the default. A hook error must not block the prompt of a person, a settings repair, or each tool call in a project that did not choose the check [WIZ 3.1, 4.2].
- B2. "onFailure": "block" is set on ONE hook only: the PreToolUse project hook workguard.py. It needs Claude Code 2.1.295 or later (2.1.328 for an mcp_tool hook); below that, setup offers level warn only [WIZ 2.1, 4.2; RA 1.6]. The UserPromptSubmit hook (decisionlog.py), the ConfigChange hook (configguard.py), and the SessionStart hook never have onFailure. On Stop and TaskCompleted, onFailure has no effect: the script blocks on its own error (autonomous only, C9).
- B3. Plugin hooks are global: a plugin hook runs in each project where the plugin is on [WIZ 4.2; RA 1.7]. So hooks/hooks.json of the plugin has only the SessionStart board brief (DISPLAY), and it exits 0 when .claude/process.json is missing. Each hook that can block is a PROJECT hook: /setup copies the scripts to .claude/hooks/, registers them in .claude/settings.json, and the team reviews them in a pull request.
- B4. The project config file is .claude/process.json (rule G1). Each hook script and each CI script reads it. In a project hook, a missing or invalid file is exit 2 with the reason (set up but broken); else a delete of the file would switch each check off [WIZ 4.2 V-19]. In the plugin hook, a missing file is exit 0.
- B5. One dispatcher: workguard.py runs the PreToolUse checks in a fixed order (locked tests, guardrail files in Bash forms, agent commit, move guard with movecheck.py and readycheck.py), because the hooks of one event run in parallel [WIZ 3.1].
- B6. Exit codes: 0 = pass; 2 = block, with the reason on stderr; level warn = exit 0 with a systemMessage. Timeout 10 s; a timeout is a failure [WIZ 4.2].
- B7. Limits of the move guard: a matcher on tracker tool names does not stop gh, az, glab, curl, or the web UI. So the move guard, the WIP check, the ready check, and the Done check (C14-C17) are guards against agent mistakes, SOFT as a lock. The daily reconcile of work-process:board finds a move outside the plugin. In Files mode, boardcheck.py as a required CI check is HARD for the board text [WIZ 2.5; SB 2.9].
- B8. The move token and the snapshot: work-process:move runs the hard check of the transition, refreshes .work-process/board.json, and writes a one-shot token (.work-process/move-token.json: item, from, to, time). workguard.py allows a tracker status write only with a matching fresh token. An agent with Bash can write the token: it is not proof of a human decision [SCR 3.4; K 3.3].
- B9. Folders [WIZ 1.2, 4.4]: .claude/hooks/ = hook scripts and their modules, committed. .dev-flow/ = CI scripts, committed. .work-process/ = git-ignored data only (decisions.jsonl, board.json, move-token.json); no script lives there. Deny rules: Edit and Write of .work-process/decisions.jsonl only. Ask rule: Edit(.claude/**) (autonomous: deny).
- B10. /setup never writes user-level settings. It reads disableAllHooks, askUserQuestionTimeout, denyInsteadOfPrompting, and defaultMode, and it warns. The report has the recovery line for a hook that blocks each tool [WIZ 2.1, 3.3].
- B11. A hook check is tested in each permission mode before a claim of HARD [SCR Q5; WIZ V4].

## C. Service level expectation (SLE), WIP, and Little's Law

- C1. History exists (at least 20 finished items of the type, from the tracker or the move history): SLE = the 85th percentile of their cycle times. The screen shows the item count and the date range. No model and no factor [OWNER; WIZ 2.3; Kanban Guide v2025.5: the SLE comes from history].
- C2. No history: the person gives "85% in N working days" as a best guess. Setup asks for no expected throughput and does no arithmetic. A number in a process.md is an example with the label "example".
- C3. The label: process.json stores "basis": "best guess, no data" or "measured, <n> items, <date range>". The board header, "## Process", and each report show the label. No report states an SLE or a throughput as a fact before 20 Done items [AU 2.4].
- C4. After 20 Done items, "/setup process" offers the measured percentile. The team adopts it at a review (stop P13).
- C5. WIP limits are starting values per person from the process, with the label "starting values, calibrate at the first review". They are not computed from a throughput [SB 2.4; SCR 4.1; AG 2.3].
- C6. Little's Law (average cycle time = average WIP / average throughput) is a measurement check only, after a finished period, on measured averages. A gap above 20% is a question at the review. It is never a gate, never a forecast, and never a hint at setup [SB 2.4; K 2.4; AG 2.3; AU 2.4].
- C7. A period forecast (Sprint or iteration) is the range of the measured throughput of the last 3 periods, or "no data". It is a planning aid, not an SLE [SCR 2.9; AG 2.1].
- C8. The start point of cycle time is the commitment point that each process names (K: entry into Next, T2 (ALIGN: handover; before: entry into Ready); SCR: first In Progress; SB: the pull into Design; AG: first In progress; AU: Building). Do not compare cycle times between processes. A return never resets the age [K 2.2; SB 2.3]. DESIGN: the Kanban Guide lets the team choose the points; one choice per process stays.
- C9. Standard Agile has no SLE by default: the SLE is an offered metric, and "an item fits one week" is a best guess without a probability [AG 2.3].

## D. A failed post-deploy check, and rollback (one rule for all)

- D1. The pipeline or a person rolls production back: the release approver, or the incident owner for a hotfix. The agent never rolls back and never deploys [PLAN 8 floor 5].
- D2. The item does not get the state Done. It is not reopened, and it does not move back into a build state. Done keeps one meaning: in production with a green post-deploy check (or the no-deploy rule, or a merged spike Verdict) [PLAN 2 loop 6; SB 2.6].
- D3. The cause is fixed by a NEW linked bug item with "source: <key>". Its route is hotfix (class expedite) when production is harmed after the rollback, else fix with a fixed date (due: the next release). It starts in Backlog (ALIGN: handover) [PLAN 2 loop 6].
- D4. The first item follows the code on the default branch. (a) The default branch holds the change (fix forward): the item stays in its last state before Done with the blocked flag "rolled back". It keeps its WIP place and its age, and the item and its linked fix count as one item for the WIP limit of that state (DESIGN: they leave with one Go; scrumban has Release 1). The next Go covers the item and the fix, and then both move to Done [AG 2.9; SCR 2.2]. (b) The default branch does not hold the change, because a revert pull request merged with its own review, or because nothing merged before the Go (autonomous variant A): the item goes to Removed with the resolution "rolled back". The work comes back only as the new linked item [SB 2.6; AU 2.12; K 3.1 note SC10].
- D5. The person at the rollback stop chooses with "rollback <key>" (fix forward) or "rollback <key> revert". Default: fix forward. When the fix is not merged in 2 working days, the board brief asks for the revert [AG 2.9]. Autonomous: always (b), by the pipeline, because no item waits for a person inside that process [AU 1].
- D6. Stop the line: while an item has the flag "rolled back", prepare-release refuses a Go for a release that does not hold the merged fix or the revert. The default branch is not releasable until then [AG 2.9 C6].
- D7. Records: the release record gets "Rolled back: <name or pipeline> (<time>): <failed check>"; the item gets the rollback comment; the change fail rate counts the release. After Done, a problem is always a new linked item.
- D8. DESIGN: one rule replaces 4 answers (back to In progress [K], stays Done [SCR], Removed [SB, AU], stays Merged [AG]). Reason: it follows plan loop 6 (a new request, not a reopen), it keeps Done true, and the item record follows the code. Transitions per process: K T12 and T34 (flag, same state), T29 and T28 (revert); SCR the Done flag, T25 (revert); SB T40 (flag), T29 (revert); AG T12 (flag), T13 (revert); AU T26.

## E. The solo-developer path (one path)

- E1. Solo = one person holds each human hat. A non-author approval cannot exist [SCR Q1; SB 2.11; AG 2.6].
- E2. The merge needs: all required checks green; the required status check "agent-review" from a CI job with its own credentials and a fresh context; 0 open blocking findings. The ruleset has approval count 0. The person merges on the host; the agent never merges [WIZ 2.8, 3.2].
- E3. The human check is the Go (P11) of the person, after the person read that review. So the Release mode is "prepare". Mode "pipeline" is refused for a solo project, because it leaves no human check after the build (DESIGN; [K T33]).
- E4. The environment option "Prevent self-review" stays off, else each deploy blocks [SB 2.11].
- E5. "## Process" and each report name it "the weaker check": the CI job is not a person [SB 2.11].
- E6. Stops of a small story: P1, P3, P5, P9; P11 per release. The daily event is the board brief only; review and retro are one session.
- E7. Available in kanban, scrumban, agile, and scrum-ai. Setup recommends Kanban for one person and warns for scrum-ai (Scrum names 3 accountabilities) [WIZ 2.3; SCR Q1]. Autonomous: the bot is the author, so the person is a non-author at A1 and A2; the rest of this path is the same [AU 2.7].

## F. Tracker writes

- F1. The default is "Tracker posts: ask" in each process [PLAN 6.4 q5, 11 q4].
- F2. A status move needs no second yes when it executes the decision that the person gave in the same turn (ready, commit, the pull by "/flow <key>", pr, go, remove), or when it copies a host record (an approval, a merge, changes requested, a pipeline result). Its template comment goes with the move. DESIGN: the decision or the host record is the yes; a second question is a question about a question [GRILL 2.2].
- F3. A move or a post that the agent starts without such a decision (a move into the refinement window, a blocked flag, a reconcile line, an age note, the results comment) waits for one yes. The daily brief holds them in one batch after one yes. The yes for the results comment is in the Go message when the same person gives both. The board move to Done never waits for a post [SCR 2.1, T3, T13; SB 2.8].
- F4. "auto" is an opt-in. It covers only the status and the results of an item that this flow built, and a template comment of a move that passed its check [PLAN 5 tracker].
- F5. A new item always needs the yes of a person, in each mode, through backlog-push [PLAN 5 tracker; backlog-push SKILL.md:47, read in the repository].
- F6. Autonomous has no person between intake and Go. So its setup asks an explicit choice at question A8: "auto" for status moves and template comments by the bot (recommended there), or "release-only". The intake record shows the line, so the intake approval covers it. A new item appears only at intake [AU A8]. DESIGN: the default of the wizard stays "ask"; autonomous cannot run with it and says so.
- F7. Setup never changes the tracker workflow. It shows instructions for the tracker admin [WIZ 3.2].

## G. Names: the machine file, the section, the Board line, skills, scripts

- G1. The machine file is .claude/process.json. No other name [WIZ 4.4].
- G2. The section of .claude/rules/delivery.md is "## Process", with "## Hard checks" as the checked mirror. processcheck.py fails CI when they differ from process.json [WIZ 3.1].
- G3. Files mode: one Markdown file per item, docs/backlog/<key>.md; the rank is the order of docs/backlog/order.md. The board state is a line of its own: "**Board:** <value>", where the value is the "files" entry of tracker_map for the state. "**Status:**" keeps spec:draft or spec:ready and nothing else [K 3.3; AG 3.3; SB 3.3]. Before the push, the flow file has the Board line. Autonomous: the line is in the copy of the flow file on the branch process/board [AU 3.3].
- G4. Files mode branches: a move before the pull and after the merge is a board commit on the default branch (a board pull request when the branch is protected; the merge by the PO is then A2 proof). A move from the pull to the merge is a commit on the item branch. WIP counts the default branch and each open item branch [SB 3.3; AG 3.3].
- G5. The decision log is .work-process/decisions.jsonl, git-ignored: typed text is personal data and SOFT [WIZ 4.4].
- G6. The move history: each move gets one move line from work-process:move: "Board: <from> -> <to> | <time UTC> | by <person> (decision <ref>) | <reason>". Place: a tracker comment, or the "## History" table of the item file in Files mode. Kanban and autonomous also keep docs/process/moves.jsonl. flowmetrics.py reads the tracker status history where setup confirmed the call, else the move lines [SB 2.7; K 2.4; AG 2.10]. The one storage for all is open question 14.
- G7. Skill names of the plugin work-process (one name per job):

| Common name | Job | Old names in the process files |
|---|---|---|
| work-process:process-setup | steps 3 and 5 of /setup | the same |
| work-process:move | the one writer of a board state | the same |
| work-process:board | daily brief, blocked flags, reconcile and move audit, the "next" proposal | board-check (SCR, AG, WIZ), board (K, SB, AU) |
| work-process:cycle, mode plan | replenishment, Sprint Planning, iteration planning | replenish (K, SB), sprint-planning (SCR), iteration plan (AG) |
| work-process:cycle, mode review | flow review, Sprint Review, Cycle Review, iteration review, autonomy review; period end (return, carry-over) | flow-review (K, SB), sprint-review (SCR), iteration review (AG), autonomy-review (AU) |
| work-process:cycle, mode retro | retrospective, policy change by pull request | retro (SCR, SB), iteration retro (AG) |
| work-process:intake, work-process:dispatch, work-process:review-gate | autonomous only | the same |

- G8. Script names: workguard.py (dispatcher), movecheck.py (transition, WIP, decision reference, Done evidence; it holds the WIP count that scrum-ai named wipcheck.py), readycheck.py (the contract H1-H8 of handover.md section 2, the same script at the hand-over and at each pull (ALIGN: handover); it holds the ready check per type and the chore and spike check that scrumban named itemcheck.py), decisionlog.py (the "ledger hook" of kanban, the "recorder" of scrum-ai and agile), configguard.py, process_lib.py, processcheck.py (also the check that kanban named "movecheck.py --validate"), boardcheck.py, prtext.py (scrumban: prtextcheck.py), sprintcheck.py (period record check; scrum-ai, agile), flowmetrics.py, pathcheck.py (agile), intakecheck.py, scopecheck.py, actorcheck.py, evidence.py, treecheck.py, childcheck.py (autonomous). DESIGN: one name per job, so one copy in plugins/work-process/shared/.
- G9. Terms: "decision log" (kanban text said "ledger"); "board brief"; "release approver"; "incident owner"; item type "hotfix" (kanban and scrum-ai said "incident").

## H. Decision words (one vocabulary)

The person types the word as the first word of the answer. A key follows when the message can mean more than one item. The rest is free text. The words are English; "ja", "nee", and "oke" count as yes, no, and ok (DESIGN: the owner works in Dutch). decisionlog.py records a line per match (SOFT, rule A1). On the host the same words are a comment by the account of the person, with a colon ("remove: <reason>"); an approval and an environment approval are host buttons.

| Word | Stop | Person | Effect |
|---|---|---|---|
| ok | P1, P2, P5, W1 | the person of the stop | take each recommended answer of the message |
| yes, no | each yes-or-no question | the person of the stop | for example a tracker post, a hand-over, "in this run or a new item?" |
| skip | P1, P5 | PO, developer | no grill; the flow file gets "grill-goal: skipped by <name> (<date>)" [GRILL 2.2] |
| change <text> | P3, P5-P9, P11 | the person of the stop | not approved; the text says what must change |
| stop | each stop | the person of the stop | the flow ends its turn; the state is saved [PLAN 5] |
| route <route> | P1, P12 | PO; incident owner | another route; at P12 "route fix" means "not an incident" |
| ready <key> | P3 | PO | the item is ready to build; a message of its own [refine.md step 6, read in the repository]; the transition handover-ready (ALIGN: handover) |
| split <key> | P3 | PO | split; the children are pushed, the parent goes to Removed (split) |
| park <key> | P3, P14 | PO | back to Backlog (B2, B6), not now; started work stays on its branch |
| commit <keys> | P4 | PO (order), developers (selection) | ready items enter Next (kanban), the Sprint, or the iteration in this order; scrumban: the next Backlog items start refinement (B1) (ALIGN: handover: the hand-over into Ready is "ready <key>", never "commit") |
| design <key> | P6, P7 | designer; tech lead | the "Approved:" or "Accepted:" line, copied with the log reference (rule A6) |
| return <key> <reason> | P5, P9, P14 | developer; PO | back to Refining by the way-back transition of the process (handover.md section 4): the item is too big, or the spec must change |
| putback <key> | - | developer | back to Next without a change (Kanban only; ALIGN: handover) |
| pr <key> | P9 | developer | push the branch and open the pull request; a new word after each return from review [K 3.1] |
| go <key or release> | P11, A2 | release approver | Go; with an environment, the approval on the host is the record |
| no-go <reason> | P11, A2 | release approver | no deploy; autonomous: back to Refining (T21; ALIGN: handover) |
| rollback <key or release> [revert] | P11, P12 | release approver; incident owner | rule D5 |
| expedite <key> [over <first key>] | P12 | incident owner | the hotfix is accepted and passes the WIP limits; "over" names the first one (rule L3) |
| remove <key> <reason> | P14; the stop right of autonomous | PO; incident owner for a hotfix; requester | Removed with the resolution |
| verdict <key> go, clarify, or kill | P3 (spike), P15 | PO | the spike or product Verdict |
| accept <key> | P13, P15 | PO | a parent outcome, or a Learn finding that becomes an item |
| express, details, apply <n>, verify, undo | W1, W2 | the person who runs /setup | [WIZ 1.1, 3.3, 4.1] |

## I. Item types and their paths through the /flow stages

- I1. The 7 item types and the route that gives each [PLAN 3.1]: story (small addition, or a child of a feature), bug (fix), chore (upgrade, refactor; work type maintenance), spike, feature (parent of 2 or more stories), epic (epic, new product), hotfix (work type incident). A hotfix restores existing functionality and adds no new functionality; new work goes to the backlog as a normal item. Intake of a hotfix: a user report, taken in by the service desk or another person (owner decision D12, 2026-12-20).
- I2. The generic board path and the checks per type (the reference; a process.md has only its own state names):

| Type | Default steps (row of "## Way of working") [PLAN 6.1; GRILL 4] | Behaviour spec checks | Generic board path | Exits |
|---|---|---|---|---|
| story | know, grill-goal, item, refine, ux, design, grill-tech, plan, build, review, pr, release-note, release, item-update, item-results, learn | specsync, speclock | Backlog, Refining, Ready, In progress, In review, Ready to release, Done | Removed from each non-terminal state (PO); back to Refining when too big |
| bug | know, grill-goal (light), item, refine, grill-tech (light), plan, build, review, pr, release-note, item-update, item-results | specsync, speclock (Now, must, Unchanged) | as story | as story |
| chore | know, item, plan, build, review, pr, release-note, item-update | none: a checks table, no Behaviour spec [SB 2.3] | as story | as story |
| spike | know, item, build (experiment in spike/), review, learn | none: question and time box | Refining, Ready, In progress, In review, Done (Verdict or ADR merged) | Removed; never /build [PLAN rev] |
| feature | to-backlog medium; the children are stories | on the children | parent: Backlog, In delivery, Done when each child is closed and the PO accepts | Removed with all open children |
| epic | to-backlog large, confirm at intake [PLAN 3.1 g] | on the children | parent above the board | Removed |
| hotfix | know, item (hotfix form), build, review, pr, release, item-update, item-results, learn (postmortem) | speclock on the one broken rule | expedite: no Refining and no Ready; at most 1 (rule L3); scope: restore only, no new functionality (D12; the reviewer and the Go check the diff: SOFT) | Removed by the incident owner |

- I3. The generic states in each process (ALIGN: handover: Backlog, Refining, and Ready for development have the same ids in the 5 processes (backlog, refining, ready), and one door into Ready, handover-ready; kanban has Next after Ready; no process has a state Intake or Options):

| Generic | kanban | scrum-ai | scrumban | agile | autonomous |
|---|---|---|---|---|---|
| Backlog | Backlog | Backlog | Backlog | Backlog | Backlog |
| Refining | Refining | Refining | Refining | Refining | Refining |
| Ready | Ready for development, then Next (commitment point) | Ready for development, Sprint Backlog | Ready for development | Ready for development | Ready for development |
| In progress | In progress | In Progress, Blocked | Design, Build | In progress | Building |
| In review | In review | In Review | Review | In review | Verifying, Awaiting Go |
| Ready to release | Ready to release | Done (merged) | Release | Merged | Releasing |
| Done | Done | Released | Done | Done | Done |
| Removed | Removed | Removed | Removed | Removed | Removed (Handed over vervallen, D14) |
| In delivery (parent) | parent above the board | parent above the board | In delivery | parent roll-up (T22, T23) | Tracking |

- I4. Types per process: story, bug, chore, and spike are board items in each process (autonomous: unattended when eligible, else built in an attended session in the same repository, D14). hotfix: kanban T15, scrum-ai T19, scrumban T30, agile T20; autonomous T30 to T33 (the agent starts at once; check 1 approves the investigation, check 2 is the Go on the sha; D11, D12). feature: a board parent in scrumban, agile, and autonomous (2-5 stories); a tracker parent above the board in kanban and scrum-ai. epic: above the board; autonomous: marked attended and split at intake (D14). The earlier text "autonomous hands it over (T2)" is vervallen (D14).
- I5. The /flow stages on the board [PLAN 2; GRILL 5]: Intake with Grill 1 round 1, Know, Grill 1 round 2, and Story = Backlog and Refining; the hand-over = the transition handover-ready into Ready for development (ALIGN: handover). Design (Grill 2, UX, tech design, plan gate) and Build = In progress. Verify = the agent part at the end of In progress (fresh review, final gate) and the human part in In review (pull request, CI, approval). Release = Ready to release, then Done. Learn = after Done; it never holds Done.

## J. The human-stop table (one format, one id set, one count rule)

- J1. Columns, in this order: Stop | Step | Person | Sees | Decides | Proof | Applies. "Stop" has the id of the process and the common id, as "H3 (P3)". "Decides" uses the words of section H. "Proof" names the source A1-A4 or the gate A5 with HARD or SOFT. "Applies" says for which items, and "batched" with its rhythm.
- J2. The common ids and names [WIZ 2.8]: P1 intake and goal; P2 open questions; P3 ready; P4 planning or replenishment (batched); P5 plan gate with Grill 2; P6 UX approval; P7 tech design acceptance; P8 lock approval; P9 final gate; P10 merge review; P11 Go (batched per release); P12 incident decision; P13 review and retro (batched); P14 cancel or remove; P15 Learn findings. Autonomous: A1 intake (acts H1-H4, one sitting), A2 last check (Go). Setup: W1 review, W2 admin commands.
- J3. The count rule: count per item only the stops where the person decides on that one item. List the batched stops (P4, P11, P13) apart, with their rhythm. List a conditional stop with its condition (P2 with a gap, P6 with UI work, P7 with an architecture signal, P8 with a high-risk rule). Each return from review adds one "pr" (P9) in kanban [K 1]. DESIGN: before this rule the 5 files counted in 3 ways (historical: kanban 7, scrumban 6 to 7, the others 5); with it each team process has 5 per item (J4).
- J4. With this rule a small story has 5 stops per item in each team process: P1, P3, P5, P9, P10; batched P4 and P11. Solo: P1, P3, P5, P9; P11 per release. Autonomous: 2 moments (A1, A2), 4 to 5 acts.
- J5. A status move is never a stop when a check can guard it [SCR 2.7]. A stop has a named person, an evidence package, the decision words, and a proof source. A stop without these 4 parts is not a stop of the table.

## K. Hand-over between processes (K1-K6 vervallen for autonomous by D11 and D14, 2026-12-20; K7 and K8 stay)

- K1. vervallen (D14). Was: an autonomous project names a team process for hand-overs (key "handover"). Replacement (D11, D14): one repository uses one work process, recorded by the setup wizard in "process" of .claude/process.json; there is no "handover" key. Work that the autonomous agent cannot do alone stays in the same repository and is built in an attended session with the same rules (pull request, checks, a Go on the sha, merge after the Go). A team process on the same code needs its own repository.
- K2. vervallen (D14). Was: autonomous hands items to the team process (T2, T2b, T11, T17, T28). Replacement: T2 marks the item "Build: attended" in Backlog; T2b is the attended pull by the process owner (Ready -> Building); T11 switches a run to attended on the same branch; T17 keeps the item in Verifying for the code owner review; T28 and the state Handed over are removed. The comment c_attended names the rule and the process owner. D13: all pushes come from the bot account, also in the attended session, so the person who approves is a non-author.
- K3. vervallen (D14). Was: the entry state of a handed-over item in the team process. Replacement: no entry into another process; the item keeps its state machine (K2).
- K4. vervallen (D14). Was: the stops owed after a hand-over. Replacement: an attended item owes the stops of the autonomous process: intake (A1), the Go (A2); a hotfix owes check 1 and the Go (D12).
- K5. vervallen (D14). Was: autonomous cycle time ends at Handed over. Replacement: each item ends in Done or Removed; attended items are counted in the same metrics, with the mark "attended".
- K6. vervallen (D11, D14). Was: a team item can go to autonomous by a new intake. Replacement: a repository has one process; moving work between processes means moving the repository to another process (K7 as a setup act), not one item.
- K7. A change of the team process (for example scrum-ai to scrumban) is a setup act: "/setup process" at a period end, as a pull request to process.json and "## Process" with a code-owner approval (P13 proof). Open items map by the generic states of I3. An item over a new WIP limit stays; the board brief lists the breach, and nobody pulls until the state is under its limit. The move history and the SLE label stay (rule C3).
- K8. A role hand-over inside one process (PO session to developer session) is the hand-off of /flow: the flow file, one comment with the state and the Next: line, and "Next: the <role> runs /flow <key>" [PLAN 5 hand-offs; GRILL 5].

## L. Other shared rules

- L1. Period end, cancel, Learn, refine: the rules of [WIZ 2.4]. Cancel: only the PO (the incident owner for a hotfix). Learn: after Done. "Is this item ready to build?" is a message of its own, and only refine sets spec:ready.
- L2. A bug found during the work: one question, "in this run or a new item?" [PLAN 2 loop 7]. A new item is a bug-item draft with "source: <key>" that waits for the yes of the PO (rule F5).
- L3. Expedite: at most 1 hotfix in process. A second incident waits at the top of the queue, and the incident owner limits the harm by a rollback. The incident owner can start it at once only with "expedite <key> over <first key>"; this is a WIP breach with a reason, and the next review lists it [K 2.3; SB 2.5]. DESIGN: one rule; scrum-ai had a swap and agile had no override.
- L4. The agent never merges, never approves a pull request, never deploys to production, and has no production credential [PLAN 8].
- L5. A missing skill gives the light form in the session, never a stop [PLAN rev M4].
- L6. Comment templates keep the names of each process until work-process:move is built. Then move has one set: decision, ready, start, blocked, return, review, results, rollback, removed, handover (DESIGN; open question 15). ALIGN: handover: the templates "decision" and "ready" are shared by the 5 processes now (handover.md section 3).
