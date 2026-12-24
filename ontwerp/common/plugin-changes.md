# Plugin changes for the work processes and the /setup wizard (merged list)

Date: 2026-12-19. Sources: plugin_map of the 5 process.json files (after the alignment), layer 3 and 4 of each process.md, setup-wizard.md layer 4, the MISSING items of the 5 test reports, and common.md (rules A-L, same folder). Process ids: K = kanban, SCR = scrum-ai, SB = scrumban, AG = agile, AU = autonomous, WIZ = the wizard. Nothing in this list is built. No file of the repository was changed.

Names follow common.md G7 and G8: one name per job.

## 1. New plugin work-process

plugins/work-process/ with .claude-plugin/plugin.json (dependencies: delivery-flow, dev-setup, dev-flow, product-flow), README.md, CHANGELOG.md, hooks/hooks.json, shared/, and the skills below; one entry in .claude-plugin/marketplace.json and one row in the plugin table of README.md; a note in CLAUDE.md (plugin count). Each skill is built with dev-build:build-skill; each Markdown file passes doccheck.py; each file stays under 500 lines.

| New skill | Needed by | Short spec |
|---|---|---|
| work-process:process-setup | all, WIZ | Steps 3 and 5 of /setup, started by dev-setup:setup. Input: the facts of step 1, the answers (people per hat with deputies, cadence, tracker state map, WIP starting values, SLE from history or a labelled best guess, check levels). Output: .claude/process.json, "## Process" and "## Hard checks" in .claude/rules/delivery.md, the project hooks in .claude/settings.json, the copied scripts in .claude/hooks/ and .dev-flow/ (with sha256 under "installed"), the docs skeleton of the process, the CI jobs (processcheck, prtext, boardcheck in Files mode, agent-review for solo and autonomous), the host and tracker commands for an admin. Checks: processcheck.py 0 errors; refuses a config without an SLE basis label; refuses autonomous without each precondition and without "handover"; refuses mode pipeline for solo |
| work-process:move | all | The one writer of a board state. Input: item key, target state, reason, decision reference. Steps: check the transition for the item type and the role in process.json; run the hard check (movecheck.py, readycheck.py); refresh .work-process/board.json; write the one-shot move token; call the tracker tool (or edit "**Board:**"); write the template comment, the move line, and the "Item status:" line of the flow file. Rules: a move into Done or Released is only a copy of a host record; never merges, never deploys; the flag "rolled back" and the revert transition of rule D; the hand-over move of rule K2; posts by rule F2 and F3 |
| work-process:board | all | Daily brief of at most 25 lines, right to left: WIP per state, blocked items with days and class, age marks at 50% and 100% of the SLE, review queue, items that wait for a person for more than 1 working day, WIP breaches, the reconcile of moves made outside the plugin and their actor. Batches the agent moves and posts that need one yes (rule F3). "next" proposes the first item by the pull order (K). After 2 working days with a flag "rolled back", it asks for the revert (rule D5). Autonomous: the digest and docs/process/board.md. It never moves an item without a yes |
| work-process:cycle, mode plan | K, SCR, SB, AG | Replenishment (K, SB: pack of ready items with 3 lines, rule and criteria counts, class, room; one question; "commit <keys>"), Sprint Planning (SCR: forecast range from the measured throughput of the last 3 Sprints, candidates in PO order, Sprint Goal draft, sprint record by pull request), iteration planning (AG: candidates in rank, the forecast of the team, iteration record). Checks: sprintcheck.py; readycheck.py for chore and spike; the Ready limit |
| work-process:cycle, mode review | all | Flow review, Sprint Review, Cycle Review, iteration review, autonomy review: the metrics of the process from flowmetrics.py, the Little's Law check on measured values, Learn items, parents with no open child, breaches and second expedites, the offer of the measured SLE after 20 Done items; period end (return not started items, carry started items over, clear the period field before the tracker closes the period) |
| work-process:cycle, mode retro | SCR, SB, AG | Data pack, 1 to 3 actions as chore items with an owner, a process change as a pull request to process.json and "## Process" with an ADR (dev-docs:doc-adr); no policy change without a reviewed pull request |
| work-process:intake | AU | Intake sitting: the 8 fields of "## Intake", intakecheck.py (complete, eligible, stale), the intake pull request under the bot identity, the hand-over at intake (T2) with the hand-over comment |
| work-process:dispatch | AU | Workflow plus skill: reads the kill switch, runs movecheck.py (room, change fail rate, budget per item), starts claude -p in the runner image with dontAsk, caps, timeout, concurrency; never merges, never deploys; a failed run goes back to Intake |
| work-process:review-gate | AU; solo path of K, SCR, SB, AG as the job "agent-review" | CI job on pull_request: read-only claude -p in a fresh context with its own credentials; one required status from the CI app; security review when riskcheck.py raises it; evidence.py writes the package for the head sha (AU) |

## 2. Planned /flow skills (plugin delivery-flow) that the processes need

| Skill (plan phase) | Needed by | What the processes add to the plan |
|---|---|---|
| delivery-flow:flow (1) | all | When "## Process" names a process, flow calls work-process:move for each status write, and the state names come from process.json. "/flow <key>" is the pull (SB). It asks "in this run or a new item?". It asks the final gate question and opens the pull request with "Refs <key>" (build opens none). It records the decision words of common.md H |
| delivery-flow:update-item (2) | SB (all) | Status and results after the yes; with a process, the status write goes through work-process:move |
| delivery-flow:prepare-release (4) | all | Release record, Go stop, post-deploy check, rollback record. New: it refuses a Go while an item has the flag "rolled back" and the fix or the revert is not merged (rule D6); it drafts the linked bug with product-flow:bug-item |
| delivery-flow:tech-design (5) | SCR, SB | The "Accepted:" line of the tech lead in arch.md; no skill writes arch.md today |
| delivery-flow:operate (6) | SB, AG, AU | Learn after Done, postmortem, findings as new requests |
| delivery-flow hook prodgate.py (7) | WIZ | Move it from the plugin hooks.json to a project hook (rule B3) |

## 3. Changes to existing skills

| Skill | Needed by | Change |
|---|---|---|
| dev-setup:setup | all, WIZ | Steps 1-8 of the wizard; new modes "/setup checks", "/setup verify", "/setup process", "/setup undo"; disable-model-invocation: true; allowed-tools only for read-only commands and setupcheck.py detect and verify; references/questions.md (rows for work-process:process-setup and delivery-flow:flow-setup), references/files.md (CI template, file list), references/starter.md (ask rules), new references/checks.md and references/verify.md, new scripts/setupcheck.py with a test |
| product-flow:refine and shared/refine.md | SCR, SB, AG | After the yes of the PO, call work-process:move to Ready (Jira option: stop after the label). The readiness message, still a message of its own, may also show the push summary and the Ready position. A shared file: sync_shared.py and a version change of each plugin with a copy |
| product-flow:backlog-push | all | Start status from the tracker map; class of service, rank, size; the types chore and spike; the readiness yes as the step 5 approval when that message showed the exact list. Files mode: one file docs/backlog/<key>.md with a key scheme, a separate "**Board:**" line, never a change of "**Status:**". AU: push after the merged intake pull request (a flag, off by default) |
| product-flow:to-backlog | SCR, SB | Accept chore and spike (today "No tasks"); the small route refines before the push, so one yes of the PO covers accept and Ready |
| product-flow:user-story | all | Split size rule from the process ("fits the SLE", "fits one week", "fits one Sprint") in place of "one sprint"; split started from the build; AU: the push step runs after the intake merge. scripts backlogtree.py: a split check (each child has a split-from link before the parent closes) |
| product-flow:bug-item | all | Hotfix form (1 broken rule, severity, incident link; the incident owner approves, and "expedite" approves the push); a "Source: <key>" line (today only "Found in:"); AU: draft-only mode and the deferred push |
| product-flow:feature | AU | The push step runs after the merged intake pull request |
| dev-flow:build | all | Pull the next item by the pull order when no key is given; agent marker; push under the identity of the developer; call work-process:move at the final gate; a spike mode (time box, spike.md, no spec lock); the answer sheet counts only for the plan gate (rule A9). AU: policy mode (off by default), the back-to-intake exit, the ticket from the approved record |
| dev-flow:review-comments | AU | Autonomous mode (off by default): push fixes without force, reply as the bot |
| dev-flow guard.py and speclock.py | WIZ | guard.py also protects .dev-flow/spec-lock.json and the Bash forms that passed; exit 2 on its own error when a lock file exists; the python chain in the hook command. speclock.py gets "check --base <ref>" |
| dev-team:deliver-story | K | After G2 the member opens the pull request; the skill then calls work-process:move for the record |
| ux-design, dev-docs, dev-build | - | No change. Used as they are: ux-design:ux-design, dev-docs:doc-adr, dev-docs:doc-changelog |

## 4. Hooks and permission rules

| Hook or rule | Script | Home | Fail mode | Needed by |
|---|---|---|---|---|
| SessionStart (startup, resume, compact): board brief | brief part of work-process:board | plugin hooks/hooks.json | DISPLAY; exit 0 without .claude/process.json | all |
| PreToolUse (Edit, Write, MultiEdit, NotebookEdit, Bash, mcp tools): dispatcher | workguard.py with movecheck.py, readycheck.py, process_lib.py | project (.claude/settings.json, .claude/hooks/) | fail closed: "onFailure": "block", exit 2 without a valid process.json; Claude Code 2.1.295 or later | K, SCR, SB, AU on; AG offered (off) |
| UserPromptSubmit (SB also PostToolUse of AskUserQuestion): decision log | decisionlog.py | project | fail open; no onFailure; SOFT | all |
| ConfigChange: settings guard | configguard.py | project; registered last | fail open | offered; AU on |
| Stop: final gate in a run | workcheck.py --final, scopecheck.py | project | the script blocks on its own error; onFailure has no effect | AU |
| PreToolUse: locked tests (exists) | dev-flow guard.py | plugin dev-flow | exit 2 on its own error only when a lock file exists | all |
| Deny rules | Read of .env and secrets; Edit and Write of .work-process/decisions.jsonl; force push, reset --hard, commit --no-verify; gh pr merge and the MCP merge tool; tracker CLI edits; deploy commands | project settings | HARD for the pattern; another command form passes | all |
| Ask rules | Edit of .claude/**, .github/workflows/**, CODEOWNERS, .dev-flow/**; the deploy commands of "## Release" | project settings (AU: deny) | HARD human gate, no record of who | all |

## 5. Scripts (plugins/work-process/shared/, standard library, one test file each, copied by sync_shared.py into the skill that names them)

| Script | Job | Runs as | Needed by |
|---|---|---|---|
| process_lib.py | read .claude/process.json, the state map, people and deputies | module | all |
| processcheck.py | model check (the prototype is in processes/_tools/ with its test); "check" compares process.json with "## Process" and "## Hard checks"; "--settings" counts the deny, ask, and hook entries | CI required check; setup | all |
| workguard.py | PreToolUse dispatcher in a fixed order: locked tests, guardrail files in Bash forms, agent commit, move guard; WORKGUARD_SELFTEST for the setup proof | hook | K, SCR, SB, AU; AG offered |
| movecheck.py | allowed transition for type and role; WIP per state and total cap ("--wip"); expedite count and the "over" word; pull order; decision reference (word, key, hat or deputy, newer than the last move); Done evidence; the flag "rolled back"; autonomous: room, kill switch, change fail rate, budget | hook module; dispatch job | all |
| readycheck.py | ready check per type: story and bug = spec:ready, specsync.py and backlogcheck.py 0 errors; chore = checks table; spike = question, time box, decision line; hotfix = the bug checks on the hotfix form | hook module; skill | all |
| decisionlog.py | match the decision words of common.md H; append one line to .work-process/decisions.jsonl (time, session, git user, word, key, at most 500 characters); only a prompt that answers an open stop (AG) | hook | all |
| configguard.py | refuse the reload of a changed settings file | hook | offered; AU |
| boardcheck.py | Files mode: transitions, WIP over the default branch and the open item branches, a decision reference | CI required check | Files mode of K, SCR, SB, AG |
| prtext.py | pull request text: "Refs <key>", template sections, size limit, no closing keyword | CI required check | all (SB first) |
| sprintcheck.py | the period record has a goal line and the item; the previous record has its Review and Retro sections | skill, CI | SCR, AG |
| pathcheck.py | the no-deploy rule (docs or build-only paths) | skill | AG |
| flowmetrics.py | the metrics of the process from the move history; the 85th percentile after 20 items; the Little's Law check on measured values; removed, expedite, and handed-over items apart | skill | all |
| actorcheck.py | read the author of a comment or a transition through the host or tracker API; exit 0 only for a listed person, never the bot | skill, CI | AU; proof A3 case 2 in SCR, SB, AG |
| intakecheck.py, scopecheck.py, evidence.py, treecheck.py, childcheck.py | intake fields and eligibility; scope, size, guarded paths; the Go package for one sha; tree of main equals tree of the candidate; children of a feature | CI, dispatch job | AU |
| setupcheck.py (dev-setup) | detect the facts with fixed GET calls; static settings check; a merge that only adds JSON entries; verify | skill | WIZ |

## 6. Shared files, data, and CI

| File | Needed by | Note |
|---|---|---|
| plugins/work-process/shared/process-common.md (from common.md) | all | One source for the rules A-L; a named copy in each skill that names it |
| The 5 process models (process.json) and one reference file per process (from each process.md) | all | Data of process-setup; processcheck.py runs on each in the tests |
| shared/refine.md | SCR, SB, AG | The readiness message change (section 3) |
| scripts/sync_shared.py (NAMED_COPIES) and tests/test_sync_shared.py | all | Entries for each new shared script and for process-common.md |
| tests/test_<script>.py for each script; evals/work-process/evals.json and triggers.json; docs/work/work-process/edit-log.md; an ADR for the work processes | all | The method of CONTRIBUTING.md |
| .github/workflows/delivery-checks.yml in a project (speclock --base, processcheck, waycheck, prtext, secret scan, agent-review) | all | Written by /setup; pinned action SHAs; merge_group trigger |
| autonomous-dispatch.yml, autonomous-review-gate.yml, autonomous-release.yml; branches process/intake and process/board | AU | Written by /setup after the read-back of each precondition |
| CODEOWNERS lines, ruleset JSON, environment "production", tracker instructions | all (offered); AU required | Applied by a person with admin rights; /setup reads them back |

## 7. MISSING items of the test reports, and open build points

| Item | Found in | Where it is in this list |
|---|---|---|
| No skill writes arch.md and the "Accepted:" line | SCR SC1 | delivery-flow:tech-design (section 2) |
| dev-flow:build opens no pull request; in a team run the member opens it | K SC1, SCR SC1 | flow step pr (section 2); dev-team:deliver-story (section 3) |
| bug-item has no link to the source item | SB SC4 | bug-item "Source: <key>" (section 3) |
| dev-flow:build has no spike route | AG C7 | build spike mode (section 3); until then the light form in the session |
| Files mode: backlog-push writes numbered files with no key | AG C12, K C22 | backlog-push Files mode (section 3) |
| The CI job agent-review for the solo path | SB F5, AG C8, K SC15 (alignment re-test) | work-process:review-gate as the job agent-review (section 1) |
| The declared new skills and scripts (move, movecheck.py, the decision log hook, board, cycle, flowmetrics.py, process-setup) and the planned flow and prepare-release | K, AG | sections 1, 2, 5 |
| Tracker move tools for Jira, Linear, and GitLab are not in the repository | SCR, SB | process-setup finds them with a tool search; the hook covers only what it found |
| The deny patterns "az boards" and "gh issue edit" also stop reads; the matcher on all mcp tools runs Python on each call; Windows without Git Bash | WIZ validation V-20, V-21, V-22 | process-setup narrows the patterns to the found tools; measure the hook time at build; test the "py -3" form in step 8 |
| The hook check in each permission mode | SCR Q5 | acceptance test of workguard.py before a claim of HARD (rule B11) |
| The acceptance test of decisionlog.py (a /loop turn, a background report, a mesh message) | SB 2.9 | test of decisionlog.py; the log stays SOFT |

## 8. Delivery order (merged from K 3.4, AG 4.4, SCR 3.6, AU 2.1)

1. /flow phase 1 (flow, flow file, pull request step). The processes need it; the other way is not true.
2. work-process, part 1: process_lib.py, processcheck.py, movecheck.py, readycheck.py, decisionlog.py, workguard.py, and work-process:move with Files mode.
3. work-process:board and work-process:cycle mode plan.
4. work-process:process-setup and the dev-setup wizard, after flow-setup (/flow phase 2).
5. prepare-release (/flow phase 4) with the rollback rule D; then work-process:cycle modes review and retro with flowmetrics.py (useful after 20 Done items).
6. The changes of section 3 in the shared batch of the plan (phase 3: refine.md, backlog-push, bug-item, build).
7. Autonomous last: intake, dispatch, review-gate, and the 5 autonomous scripts; it needs /flow phases 1, 4, and 6 and a team process for the hand-over.
