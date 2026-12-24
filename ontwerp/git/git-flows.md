# Git flows per git methodology, for the 5 work processes and /flow

Date: 2026-12-19. Author: research agent (work folder; no repository change). Status: proposal for the owner. ROUND3 (2026-12-20): the owner decisions D4-D8 of ../common/decisions-round3.md are binding; R2, R5, the new R8-R11, the diagram of 2.1, 4.1 G2, 4.3, X5, O1, and O2 follow them (marked ROUND3). D11 and D11b (2026-12-20): one repository, one work process; a hotfix in an autonomous repository follows the autonomous rule; the main ruleset also on release/* (R11, 2.2, 4.2).
Reads: processes/common/common.md [COM], comparison.md, the 5 process.md files [K, SCR, SB, AG, AU], setup/setup-wizard.md [WIZ], round2/plans/plan-final-v2.md [PLAN] and plan-v3-grill.md, and in the repository plugins/dev-flow (build, review-comments, hooks), plugins/dev-team/skills/deliver-story, plugins/dev-setup/skills/setup/references/files.md.
Precedence: an owner rule, then [PLAN], then [COM], then this file. This file adds no human stop: each git event maps to a stop that [COM J2] has (P9 final gate, P10 merge review, P11 Go, P12 incident) or to a check.
Labels. Sources [G1]-[G43] are in the list at the end, each with URL, author or organisation, date or version, and a quote. Strength: PRIMARY (official definition or vendor documentation), EVIDENCE (measured study, sample given), PRACTICE (2 or more independent sources), OPINION (one author). DESIGN: a decision of this file, with the reason. A claim without a source is only in the UNVERIFIED list, and no rule here uses it.
Who acts: **person** (a named role of [COM A10]: developer, reviewer, release approver, incident owner, requester), **agent** (a Claude Code session or the bot), **server** (git host rule or CI job; HARD when setup read it back [WIZ 3.3]).

## Layer 1: outline

### 1.1 The methodologies

| Methodology | Branches and lifetime | PR target | Release and tag | Hotfix | Revert, rollback | Fits (source says) | Evidence |
|---|---|---|---|---|---|---|---|
| Trunk-based development (TBD) [G1] | one trunk; short-lived feature branches "a couple of days" [G2], "no more than a few hours" [G7]; or commits straight to trunk, "v small teams" [G1] | trunk, after "a prioritized code review" and CI [G2] | from trunk with a tag [G4 "Tag instead of branch"], or a release branch cut "just in time" [G4]; teams with a high cadence "do not need ... release branches" [G5] | fix on trunk with a test, then cherry-pick to the release branch, never the other way [G4]; or "roll forward" on trunk [G5] | revert on trunk; a release branch can be made later from a tag [G5] | any size with PR branches; direct commits: small teams, "less than 16" without agents [G3] | EVIDENCE: 2016 (n > 4,600) and 2017 (n = 3,200) [G8, G9]; DORA capability [G7] |
| GitHub flow [G13] | one default branch; one branch per change; "delete your branch" after merge | default branch | not defined by [G13] | not defined; same flow | GitHub revert makes a new PR [G33] | not stated by [G13]; Driessen advises it for continuous delivery [G12] (OPINION) | none found |
| Git flow [G12] | main and develop (eternal); feature, release-*, hotfix-* | feature to develop; release-* and hotfix-* to main and develop | each merge into main "is a new production release by definition"; tag on that merge commit | hotfix-* from main, back into main and develop (or the open release branch) | not defined | author 2020: for "explicitly versioned" software or "multiple versions ... in the wild"; for continuous delivery "a much simpler workflow (like GitHub flow)" [G12] | none found |
| GitLab flow [G17, G18] | main; environment branches (pre-production, production); or release branches v1, v2 | main; then main is merged into production to release [G17] | the merge into production is the release [G17] | not on the pages read (UNVERIFIED U1) | not defined | "multiple interdependent services" [G18]; several versions kept [G17] | none found |
| Microsoft Release Flow [G14, G15, G16] | main; short-lived topic branches users/<name>/...; releases/M<n> per sprint (source name; this design uses release/M<n>, R11) | main | a new releases/M<n> branch per sprint is deployed; old one is left [G15] | "starting in master", then cherry-pick into the release branch [G15] | not defined; ring deploys [G15] | hundreds of developers, "over 200 pull requests a day" [G15]; releases per 3-week sprint [G14] | none found (vendor report) |
| OneFlow [G19] | one eternal branch; feature, release/<v>, hotfix/<v> | main (master) | tag at the tip of release/<v>, then merge into main | hotfix/<v> from the latest version tag; patch number up | not defined | "every new production release is based on the previous release"; continuous delivery: "most likely ... too heavy" [G19] | none found |
| Ship/Show/Ask [G20] | mainline; short branches "rebase ... often" | mainline | not defined | not defined | not defined | high trust: "Approval ... should not be a requirement" [G20] | OPINION; the author gives no data [G20] |

Merge methods (facts per host):

| Method | GitHub [G23] | GitLab [G35] | Azure DevOps [G41] | Effect for the processes |
|---|---|---|---|---|
| Merge commit | default; all branch commits plus a merge commit | default | "Basic merge (no fast-forward)" | keeps the rule commits of build.md:17 on main; revert needs git revert -m 1 [G34] |
| Squash | one new commit | a setting, also with a merge commit | "Squash merge" | one commit per item on main; revert = one commit |
| Rebase or fast-forward | rebase "re-writing ... with new commits" | fast-forward only when main "has not diverged"; semi-linear | "Rebase and fast-forward", semi-linear | linear history; new SHAs on GitHub |
| Queue | merge queue: public repos of an organization, or private repos on Enterprise Cloud [G24]; CI needs the merge_group event | merge train: Premium, Ultimate [G36] | none read | the queue tests a merge group commit, not the PR head |

Important facts for the design. (F1) No GitHub merge method leaves the PR head sha X as the head of main: a merge commit and a squash make a new commit, and rebase writes new commits [G23]. So "the Go is bound to one sha" can be checked only as tree equality after the merge (treecheck.py [AU 2.6]), or as a deploy of the merge commit itself. (F2) "Require branches to be up to date before merging" is the strict mode and "the default behavior for required status checks" [G25]; the team ruleset of [WIZ 3.2] sets strict_required_status_checks_policy false. (F3) Environment required reviewers: on GitHub Free, Pro, and Team "only available for public repositories" [G30, G31]. (F4) GitLab deployment approvals and protected environments: Premium, Ultimate [G37, G38]; protected tags: Free [G39]. (F5) DORA 2024: per 25% more AI adoption, delivery stability -7.2%; the authors suspect larger change lists and name "small batch sizes" as the basic [G10] (EVIDENCE, hypothesis by the authors).

### 1.2 Recommendation per process

| Process | Methodology | Merge | Release | Reason |
|---|---|---|---|---|
| kanban | TBD with short-lived branches and a PR (one item = one branch = one PR) | squash | tag on main at the Go; deploy the tag | release on demand [COM comparison]; DORA evidence for short branches and no code freeze [G8, G9]; Driessen advises the simple flow for continuous delivery [G12]; the tag makes the rollback target and the release record (DESIGN) |
| scrumban | same as kanban | squash | same | same reasons; release on demand [COM comparison] |
| agile | same as kanban; a release branch only "just in time" when one release needs hardening [G4] | squash | tag at the Go, at least once per iteration [COM comparison] | iteration cadence needs no branch per iteration [G5]; hardening is the exception (DESIGN) |
| scrum-ai | same as kanban; Release Flow is offered when the team deploys once per Sprint | squash | tag per Go (P11 batched per Sprint or per release) | Release Flow is TBD with a branch per sprint [G15]; a team of 2-9 has no need of it at setup (DESIGN), the tag gives the same rollback target |
| autonomous | GitHub flow, nothing merged before the Go: variant A deploy before merge, variant B approve then merge [AU 2.6]; strict up to date; no merge queue | squash | the pipeline tags the deployed commit at T25 | the only form in which a No-go leaves main unchanged (section 3); F1 and F2 |
| /flow | the methodology of the project | from process.json | the Release stage | flow pushes and opens the PR after the yes at the final gate and never merges [PLAN merge notes "Pull request"; PLAN 11 q3] |

DESIGN reasons for squash: one commit per item key on main gives one "Merged: <sha>" [K T9], a release note from git log, and a revert of one commit without -m [G34] (rule D4b of [COM]). Cost: the rule commits of build.md:17 stay only in the PR. ROUND3, owner decision D4: squash is the method for one item, not for each merge: a merge commit (--no-ff) for a long or shared branch and for a back-merge; git cherry-pick -x between main and a release branch; a revert as a new pull request [GR 1.4 rows 1, 3, 4, 5, 9].

### 1.3 Git rules for all methodologies (DESIGN, from [COM] and the sources)

- R1 Item branch. One branch per item, named <type>/<key>-<slug> (feat, fix, chore, spike, hotfix), from the up-to-date base branch of the methodology. The agent creates it at the first build step (build.md:7). The branch is evidence of the start; the move to In progress is the decision of the person [COM C8, F2].
- R2 Push. The agent pushes only its item branch, only after the developer typed "pr <key>" at P9 [K T7, SC1; PLAN 11 q3], and fix commits after a return (review-comments SKILL.md:34), never with force (review-comments SKILL.md:17; [WIZ C5]; ROUND3: D5 keeps this rule for the agent; a person may push a rebased own branch with --force-with-lease --force-if-includes, see R8). Never to main ([WIZ C10]), nor to develop, release, or production branches (the rulesets of 4.2; DESIGN). Never a tag. A release branch is created by a person or the pipeline, never by the agent. Autonomous: the bot pushes at T9 and updates at T24 [AU 3.1]. dev-team: the person pushes (deliver-story SKILL.md:107).
- R3 Merge. A person merges after a non-author approval and green required checks [COM L4, A2]; solo: the agent-review check [COM E2]. Autonomous: the server merges by auto-merge that the release approver enabled at the Go [AU 2.6].
- R4 Tag. The deploy pipeline makes the tag on the deployed commit after the Go; a tag ruleset blocks a move and a delete of release tags [G25, G26]. The previous tag is the rollback target. DESIGN: the tag binds the release record to one sha.
- R5 Hotfix (team processes; ROUND3, owner decision D6, corrected 2026-12-20: main first). Route A: when main holds no merged item without a Go (Ready to release, or the equivalent state, is empty), the hotfix branch hotfix/<key>-<slug> starts from main: test, PR, P10, squash merge, Go, roll forward [G5; GR S23]. Route B: when main holds merged items without a Go, the fix still goes to main first by a normal PR (hotfix/<key>-<slug> from main, P10, squash merge) [G4 "Fix production bugs on Trunk"; G15; GR S18, S23]. Then the incident owner creates release/<production tag> from the production tag [G5 retroactive branch]; the agent pushes hotfix/<key>-pick with `git cherry-pick -x` of the squash commit and opens a second PR to the release branch, reviewed in the same sitting by the P10 reviewer (one more act, no new stop) [D4; GR S4 -x]; the release approver gives the Go for the new tag on that branch. Never fix only on the release branch [D6]. The release branch is deleted after the next release from main. At most 1 hotfix [COM L3]. The pick PR to release/<production tag> has the main ruleset (D11b), so its review is HARD. Autonomous repositories: R11.
- R6 Revert. A revert is a new PR with its own review [G33; COM D4b]. After a revert of a merge, the same branch cannot merge again ("later merges will only bring in tree changes introduced by commits that are not ancestors" [G34]), so the work comes back as a new item and a new branch [COM D3].
- R7 Branch age. The board brief lists each item branch older than 1 working day, and flowmetrics.py counts active branches and merges per day, the measures of [G7] and [G11]. A warning, never a gate (DESIGN; open question O5).
- R8 Branch update (ROUND3, owner decision D5). Rebase on main only an own branch that is not pushed, or that is pushed but has no open PR and no other person or agent building on it. A person may push a rewritten own branch with --force-with-lease --force-if-includes only while no pull request is open and nobody else builds on that branch; once a pull request is open, main is merged into the branch, and the agent never force-pushes (D5). [GR S2, S3, S20, S21; R2]
- R9 Worktrees (ROUND3, owner decision D7). One worktree for each agent and for each item that runs at the same time as another item: `git worktree add -b <branch> ../<repo>-<key> <start>`; each worktree has its own port and its own test database; the person or agent that created it removes it after the merge (`git worktree remove`, `git worktree prune`) [GR S7, 2.5]. Claude Code `--worktree` cannot set the branch name (it makes worktree-<name>) [GR S34], so R1 uses `git worktree add`. Autonomous: each run has its own runner checkout.
- R10 Signed commits (ROUND3, owner decision D8). Not required. When an owner requires them, rebase-and-merge is out, because GitHub cannot sign the new commits [GR S9, S11].
- R11 One repository, one work process (ROUND3, owner decisions D11, D11b). The setup wizard records the work process per repository; a team process that works on the same code needs its own repository. In an autonomous repository a hotfix follows the autonomous rule: own branch and PR, required checks, a human Go bound to that sha, the hotfix first in the Go order, then merge to main and deploy; main holds only approved versions, so a rollback to main never deploys work without a Go. The setup wizard always applies the main ruleset to release/* too, so the review of a cherry-pick to a release branch is HARD in every process [D11b]. Release branch names: every release branch of the design is release/<name> (release/<production tag> for a hotfix on route B, release/M<n> for a Release Flow sprint branch), so the one protected pattern release/* covers all of them; Microsoft names its sprint branches releases/M<n> [G15], which is the source name only.

## Layer 2: per methodology

Common hard checks at each git event (the per-methodology parts add only their own):

| Git event | Check | Strength | Who |
|---|---|---|---|
| commit (agent) | lint and format hook, deny --no-verify [WIZ C7]; locked tests guard (guard.py) [WIZ C3] | HARD in the session with onFailure block | agent, harness |
| commit (person) | pre-commit framework [WIZ C8] | SOFT (--no-verify) | person |
| push | ruleset: no direct update of protected branches, no force push [WIZ C10]; secret push protection [WIZ C6] | HARD on the server | server |
| PR opened | prtext check "Refs <key>", speclock --base [WIZ C11, 3.1] | HARD as required check | server |
| review | 1 approval by a non-author and not the last pusher; dismiss stale approvals [G25; G41 "Prohibit the most recent pusher"; G40] | HARD after V7 and V8 [WIZ 3.3] | person (reviewer) |
| merge | required checks from the pinned CI app; deny gh pr merge for the agent [WIZ C12] | HARD on the server | person; server |
| tag | tag ruleset: update and deletion restricted (creation restricted where a bypass list exists: organization repos only [G29]) | HARD on the server | pipeline |
| deploy | environment with a required reviewer, prevent self-review [G30]; ask rule on deploy commands [WIZ C18] | HARD where available (F3, F4) | person (release approver); pipeline |
| post-deploy | post-deploy check job; rollback job [WIZ C19] | HARD as pipeline job | pipeline |

Generic states [COM I3]: Ready, In progress, In review, Ready to release, Done. Names per process: kanban as generic; scrum-ai In Progress, In Review, Done (merged), Released; scrumban Build, Review, Release, Done; agile In progress, In review, Merged, Done. Diagram branch names use "-" because the gitGraph page documents no "/" in names [G43].

### 2.1 Trunk-based development, short-lived branches (recommended for the 4 team processes)

```mermaid
gitGraph
  commit id: "r1" tag: "v1.4"
  branch release-1.4
  checkout main
  branch feat-K12
  commit id: "K12 R1"
  commit id: "K12 R2"
  checkout main
  merge feat-K12 id: "K12"
  branch hotfix-K20
  commit id: "K20 fix"
  checkout main
  merge hotfix-K20 id: "K20"
  checkout release-1.4
  cherry-pick id: "K20" parent: "K20 fix" tag: "v1.4.1"
  checkout main
  commit id: "r3" tag: "v1.5"
```

Read (ROUND3, D6 route B, main first): K12 is merged and waits for its Go, so main holds work without a Go. Hotfix K20 merges to main by a normal PR; then the incident owner cuts release-1.4 from the production tag v1.4 (drawn early, made late [G5]), K20 is cherry-picked with -x onto it, and the pick is released as v1.4.1 (R5). The next Go tags main as v1.5. The release branch is deleted after v1.5 runs, after its tag exists [G4]. Rendered with mermaid 11 in round 3: no syntax error.

```mermaid
flowchart LR
  RD[Ready] -->|"person: pull; agent: branch from main"| IP[In progress]
  IP -->|"developer: pr key; agent: push, open PR"| IR[In review]
  IR -->|"reviewer: changes; server: red check"| IP
  IR -->|"reviewer: approve, merge; server: checks"| RR[Ready to release]
  RR -->|"release approver: Go; pipeline: deploy, tag, check"| DN[Done]
  RR -->|"pipeline or person: rollback to last tag"| RR
```

Own checks: branch age warning (R7). Direct commits to trunk [G3] are not used: no PR means no P10 approval [COM A2], and an agent push to trunk breaks [WIZ C10] and the floor "the agent never merges" [COM L4].

### 2.2 GitHub flow (autonomous; and the same item path as 2.1)

```mermaid
gitGraph
  commit id: "m1" tag: "v7"
  branch feat-A3
  commit id: "A3 R1"
  commit id: "A3 R2"
  checkout main
  merge feat-A3 id: "A3" tag: "v8"
  branch fix-A4
  commit id: "A4 fix"
  checkout main
  merge fix-A4 id: "A4" tag: "v9"
```

Autonomous variant A: the PR head X is up to date with main, X deploys to production after the environment approval (the Go), the post-deploy check runs, and then the rule "Require deployments to succeed before merging" lets the server merge [G25; AU 2.6]. Variant B: the Go is an approving review on X, the server merges by auto-merge [G32], and the pipeline deploys the merge commit with a tree equal to X [AU 2.6; F1]. A hotfix stays in the autonomous repository (R11, D11): it follows the same path with its own branch and PR, first in the Go order, and merges only after its Go. A rollback in variant A deploys main again, which never held X [AU 2.6].

```mermaid
flowchart LR
  BL[Building] -->|"bot: push, open PR (T9)"| VF[Verifying]
  VF -->|"server: checks on X, staging (T14)"| AG[Awaiting Go]
  AG -->|"server: main moved; bot: update (T24)"| VF
  AG -->|"release approver: Go on X, auto-merge (T20)"| RL[Releasing]
  RL -->|"pipeline: deploy, check, merge, tag (T25)"| DN[Done]
  RL -->|"pipeline: rollback (T26)"| RM[Removed]
```

Own checks: strict up to date (F2); environment approval with prevent self-review (A) or review with dismiss stale approvals and last-push approval (B) [G25, G30]; required_deployments ["production"] (A) [G26]; auto-merge on (allow_auto_merge [G27]); deploy job refuses a sha other than X; Releasing WIP 1; no merge queue (section 3).

### 2.3 Git flow

```mermaid
gitGraph
  commit id: "m0" tag: "1.0"
  branch develop
  branch feature-S5
  commit id: "S5 R1"
  checkout develop
  merge feature-S5 id: "S5"
  branch release-1.1
  commit id: "bump 1.1"
  checkout main
  merge release-1.1 id: "rel" tag: "1.1"
  checkout develop
  merge release-1.1 id: "back"
  checkout main
  branch hotfix-1.1.1
  commit id: "H fix"
  checkout main
  merge hotfix-1.1.1 id: "hf" tag: "1.1.1"
  checkout develop
  merge hotfix-1.1.1 id: "hf back"
```

```mermaid
flowchart LR
  IP[In progress] -->|"agent: push feature branch, PR to develop"| IR[In review]
  IR -->|"reviewer: approve, merge to develop"| RR[Ready to release]
  RR -->|"release approver: release branch; agent: PR to main"| GO{P11}
  GO -->|"release approver: approves PR = Go; person merges; pipeline: tag, deploy, check"| DN[Done]
  GO -->|"no-go: release branch stays open"| RR
```

Changes for the processes (DESIGN): the release PR to main is the P11 record (A2) when the ruleset on main asks for the release approver as reviewer, so no new stop. The merge back to develop is a second PR that the reviewer approves and merges in the same sitting (one more act, no new stop). Own checks: rulesets on main, develop, and release-* [G25]; merge commit with --no-ff semantics [G12] instead of squash.

### 2.4 GitLab flow (environment branches)

```mermaid
gitGraph
  commit id: "m1"
  branch production
  commit id: "p-start"
  checkout main
  branch feat-G7
  commit id: "G7 R1"
  checkout main
  merge feat-G7 id: "G7"
  checkout production
  merge main id: "deploy" tag: "p-2026-12-19"
```

```mermaid
flowchart LR
  IP[In progress] -->|"agent: push, MR to main"| IR[In review]
  IR -->|"reviewer: approve, merge"| RR[Ready to release]
  RR -->|"release approver: approves MR main to production = Go; pipeline: deploy, check"| DN[Done]
```

The commit p-start is a drawing aid: in a render test with mermaid 11, a merge into a branch without a commit of its own failed ("Cannot merge branch 'main' into itself").
Changes: the MR from main to production is the Go; it is HARD only with approval rules and deployment approvals (Premium [G37, G40]); on Free it is SOFT. Hotfix and cherry-pick rules are not on the current GitLab pages (U1); this design uses R5. The old GitLab flow docs page gives HTTP 404 on 2026-12-19 (docs.gitlab.com/topics/gitlab_flow/); the current docs have "Branching strategies" [G18].

### 2.5 Microsoft Release Flow

```mermaid
gitGraph
  commit id: "m1"
  branch topic-S9
  commit id: "S9 R1"
  checkout main
  merge topic-S9 id: "S9"
  branch release-M130
  commit id: "M130 cfg"
  checkout main
  branch topic-H2
  commit id: "H2 fix"
  checkout main
  merge topic-H2 id: "H2"
  checkout release-M130
  cherry-pick id: "H2" parent: "H2 fix"
```

```mermaid
flowchart LR
  IR[In review] -->|"reviewer: approve, merge to main"| RR[Ready to release]
  RR -->|"release approver or pipeline: cut release/Mn"| GO{P11}
  GO -->|"release approver: environment approval; pipeline: deploy Mn, tag, check"| DN[Done]
  DN -->|"hotfix: PR to main, then pick PR to Mn (R5)"| GO
```

Own checks: the main ruleset also on release/* (PR, non-author approval; D11b, R11) [G25; G41]; the release branch is not merged back [G16].

### 2.6 OneFlow

```mermaid
gitGraph
  commit id: "m1" tag: "2.3.0"
  branch feature-L4
  commit id: "L4 R1"
  checkout main
  merge feature-L4 id: "L4"
  branch release-2.4.0
  commit id: "bump" tag: "2.4.0"
  checkout main
  merge release-2.4.0 id: "rel"
  branch hotfix-2.4.1
  commit id: "fix" tag: "2.4.1"
  checkout main
  merge hotfix-2.4.1 id: "hf"
```

The hotfix branch is cut from the latest version tag [G19]; the diagram cuts it from main, which holds the tag at that point.
```mermaid
flowchart LR
  IR[In review] -->|"reviewer: approve, merge to main"| RR[Ready to release]
  RR -->|"release approver: release branch; agent: bump PR"| GO{P11}
  GO -->|"release approver: Go; pipeline: tag tip, deploy, check; person: merge to main"| DN[Done]
```

### 2.7 Ship/Show/Ask

```mermaid
gitGraph
  commit id: "ship"
  branch show-X
  commit id: "X"
  checkout main
  merge show-X id: "merged now"
  branch ask-Y
  commit id: "Y"
  checkout main
  merge ask-Y id: "after review"
```

```mermaid
flowchart LR
  IP[In progress] -->|"Ship: push to main"| X1[not allowed]
  IP -->|"Show: own merge at once"| X2[only solo path E2]
  IP -->|"Ask: PR, wait for review"| IR[In review = 2.1]
```

Only "Ask" fits the processes; it is 2.1. "Show" is the solo path of [COM E2] when the required agent-review check gates the merge. "Ship" and an ungated "Show" conflict with the owner rule (a named person approves) and with [G20] "Approval ... should not be a requirement".

## Layer 3: the matrix

W = works; C = works with changes; N = does not work.

| Methodology | kanban | scrum-ai | scrumban | agile | autonomous |
|---|---|---|---|---|---|
| TBD, direct commits | N: no PR, so no P10 [COM A2]; agent push to trunk [WIZ C10] | N: same | N: same | N: same | N: commits are on main before the Go |
| TBD, short-lived PR branches | W | W | W | W | C: the PR waits up to 5 work days for the Go [AU T23], longer than 1 day [G7]; use 2.2 |
| GitHub flow | W | W | W | W | W with variant A or B [AU 2.6] |
| Git flow | C: develop adds a branch with no gain for release on demand [G12 note]; release PR = P11 | C: release-* per Sprint; release PR = P11 | C: as kanban | C: release-* per iteration | N: items are on develop before the Go, so a No-go leaves the shared branch changed; one Go per item [AU 2.13] is not possible |
| GitLab flow | C: MR main to production = Go; HARD only on Premium | C: same | C: same | C: same | N: items are on main before the Go; the production MR takes all of main |
| Release Flow | C: one release branch per Go, as [G4] "just in time" | W | C: as kanban | W: per iteration | N: items are on main before the Go |
| OneFlow | C: release branch per release; [G19] says too heavy for continuous delivery | C | C | C | N: items are on main before the release |
| Ship/Show/Ask | C: Ask only (= 2.1) | C: Ask only | C: Ask only | C: Ask only; Show only on the solo path E2 | N: Ship and Show merge without the Go |

Autonomous needs (1) nothing on main before the Go and (2) the Go bound to one sha:

| Form | (1) | (2) | How |
|---|---|---|---|
| GitHub flow, variant A | yes | yes: the deployed sha is X | environment approval on the job that deploys X; required_deployments; strict up to date; merge after the deploy; tree of main = tree of X (F1) [G25, G26, G30; AU 2.6] |
| GitHub flow, variant B | yes | yes, by tree: the merge commit has the tree of X | approving review on head X; dismiss stale; last-push approval; strict; deploy the merge commit; treecheck.py [AU 2.6] |
| Same with a merge queue | yes | no: the queue tests a merge group commit on a temporary branch, not X [G24]; and it is not available on private repos below Enterprise Cloud | not used (DESIGN; supports AU 2.6, against WIZ C28; contradiction X7) |
| All other rows | no | - | see the matrix |

## Layer 4: setup and plugin changes

### 4.1 What /setup asks (step 3, with the process; one screen; facts are detected, not asked)

Facts read in step 1 (DESIGN): host and plan, owner type (organization or user), visibility, default branch, existing branches (develop, release/*, production), existing tags (pattern), current rulesets or policies, merge settings.

| Question | Recommended answer | Note |
|---|---|---|
| G1 Git methodology | 1.2 per process | autonomous: only 2.2 |
| G2 Merge method | squash for one item; merge commit only where the project has long or shared branches (ROUND3, D4) | sets allowed_merge_methods [G26] and the repo flags [G27] |
| G3 Release marker | tag on main | release branch only for Release Flow, git flow, OneFlow |
| G4 Tag pattern | the detected pattern, else v<major>.<minor>.<patch> | open question O4 for apps without versions |
| G5 Item branch pattern | <type>/<key>-<slug> | default of build.md:7 is feat/<item>, fix/<item> |
| G6 Merge queue | no | offered only on an organization public repo or Enterprise Cloud [G24]; never for autonomous |

process.json gets (DESIGN): "git": {"methodology": "tbd-pr", "base": "main", "pr_target": "main", "item_branch": "<type>/<key>-<slug>", "merge": "squash", "release": "tag", "tag_pattern": "v*", "branch_age_warn_days": 1, "merge_queue": false}. "## Process" gets one line: "Git: <methodology>; PR to <target>; merge <method>; release by <tag or branch>". processcheck.py checks that both say the same [COM G2].

### 4.2 What /setup writes (shown in step 7, applied by "apply <n>", read back in step 8 [WIZ 3.2, 3.3])

| Methodology | GitHub | GitLab | Azure DevOps |
|---|---|---|---|
| all | ruleset "delivery-main" of [WIZ 3.2], applied to the default branch and to release/* (D11b; WIZ C29) plus pull_request.allowed_merge_methods [G2 answer] [G26]; required_linear_history when squash or rebase [G25]; PATCH repo: allow_* per G2, delete_branch_on_merge true [G27; G13 "delete your branch"]; tag ruleset target tag, include the G4 pattern, rules update and deletion (creation with a bypass list in an organization repo [G29]) | protected main [WIZ 3.2]; merge method setting; protected tags with "Allowed to create" = maintainers [G39] | branch policies [WIZ 3.2]; Limit merge types [G41]; "Prohibit the most recent pusher" on [G41] |
| TBD, GitHub flow (team) | as all; strict checks as the host default (F2) | as all | as all |
| autonomous (2.2) | strict_required_status_checks_policy true; required_deployments ["production"] (A); allow_auto_merge true; environment production with required reviewers and prevent self-review; deployment branch policy for the item branch pattern (U7) [G26, G27, G30, G31] | refused on Free [AU 2.6] | environment Approval check with approvers who cannot approve their own runs [G42] |
| Git flow | rulesets also on develop and release-*, hotfix-* | protected develop, release-* | policies on develop and prefix release/ [G41] |
| GitLab flow | ruleset on production with the release approver as required reviewer (code owner of the branch) | protected production; approval rule on MRs to production; deployment approvals (Premium) [G37, G40] | policy on production |
| Release Flow, OneFlow | the ruleset of row "all" covers release/* (D11b; R11: all release branches are release/<name>) | protected release/* (POST, wildcard) | the policies of row "all" also with --branch release --branch-match-type prefix [G41] |

Each write prints its undo line [WIZ 3.2]. A plan without the feature gets "NOT AVAILABLE" and the check is SOFT in the report (F3, F4).

### 4.3 Changes to dev-flow:build and other existing skills (file:line in the repository today)

| Today | Change (DESIGN) |
|---|---|
| plugins/dev-flow/skills/build/references/build.md:7 "Use the branch rules of the project guide. Else, name the branch feat/<item> (a bug: fix/<item>)" | read "git.item_branch" and "git.base" of process.json; create the branch from the up-to-date base; type hotfix gets hotfix/<key> (R1, R5) |
| build.md:8 base commit in plan.md and review.md | write also the base branch |
| build.md:17 commit message "<item key>: R<n> <rule title>" | keep; with squash the PR title "<key>: <title>" becomes the commit on main (squash_merge_commit_title PR_TITLE [G27]) |
| final-gate.md:11 "Next: open the pull request, ..." | name the PR target from "git.pr_target" |
| final-gate.md:28-29 How to undo: "The revert of the commits" | name the revert for the merge method: one commit (squash) or "git revert -m 1" (merge commit) [G34] |
| SKILL.md:52 final gate; the pr step of flow (plan-final-v2.md:197) | push only the item branch and only after "pr <key>" (R2); never a tag; never a protected branch |
| review-comments SKILL.md:17 and :34 (no force push; merge or rebase own commits) | keep "no force push"; ROUND3, D5: with an open PR merge main into the branch, rebase only commits that are not pushed (R8); a push dismisses stale approvals by the ruleset, so the reviewer approves again (G25) |
| deliver-story SKILL.md:33 "Create the branch ... from the current commit" | from the up-to-date base branch of process.json |
| deliver-story SKILL.md:107 "Do not push and do not open a pull request" | keep (the person pushes in a team run) |
| dev-setup references/files.md:83 "on: pull_request" | add merge_group only when G6 is yes [G24]; WIZ 3.1 (setup-wizard.md:315) has it already |
| dev-flow hooks/hooks.json: guard for locked tests only, no git rule | no change; the git deny rules are project settings by /setup: add git push of tags, git tag -f, git push --delete, and gh release create to the deny list of [WIZ C5] |

New in the plugin work-process (designed, not built): work-process:move reads the host events and moves: PR opened -> In review, changes requested -> In progress, merged (sha, method) -> Ready to release, deploy and post-deploy check green with the tag -> Done [K T7-T10; SB T23-T27; AG T6-T10; SCR T10-T16]. flowmetrics.py adds active branches, branch age, and merges per day [G7, G11]. prepare-release lists git log <last tag>..<sha> for the Go message, and refuses a Go while a "rolled back" flag is open [COM D6].

### 4.4 Files mode

Files mode writes board commits on the default branch [COM G4]. With a protected default branch each such move is a board PR; the PO merge of it is A2 proof [COM G4]. This is the same in each methodology.

## Contradictions found

- X1 Branch lifetime: "no more than a few hours" and "at least once a day" [G7], "Teams should avoid keeping branches alive more than a day" [G9] (EVIDENCE) against "should only last a couple of days" [G2] (author of the TBD definition). R7 uses 1 day (EVIDENCE wins on the number).
- X2 Microsoft Learn: in GitHub Flow "pull requests must deploy to production for testing before they can merge" [G14]; the GitHub flow page has no deploy step [G13]. PRIMARY for GitHub flow is [G13]. Variant A uses the GitHub rule of [G25], not the claim of [G14].
- X3 DORA 2017 says the "GitHub-recommended workflow suggests ... only periodically merging to trunk" [G9]; [G13] states no period.
- X4 Reviewers: "Two reviewers is an optimal number [based on research]" [G16] against the DORA pitfall "a heavyweight code review process that requires multiple approvals" [G7]. This design keeps 1 approval (DORA is EVIDENCE; the research of [G16] was not read, U5).
- X5 Release fixes: [G16] shows fixes in the release branch, then a port to main; the same page says the Azure DevOps team makes changes in mainline first, as [G15] and [G4]. R5 uses main first. ROUND3: the corrected owner decision D6 confirms main first; the earlier D6 wording (release branch first) is withdrawn.
- X6 Tags: [G16] "Why not use tags for releases?" against [G4] "Tag instead of branch". R4 uses tags, because the rollback job and the release record need one fixed sha (DESIGN).
- X7 Input files: [WIZ C28] and [WIZ 3.2] (setup-wizard.md:157, :357) list a merge queue for autonomous; [AU 2.6] (process.md:122) says "merge queue is not used". This file supports AU: a queue tests a merge group commit, not X [G24], and the feature is not available on private repos below Enterprise Cloud [G24].
- X8 [WIZ 3.2] says the two GitHub pages differ on required reviewers for private repositories. On 2026-12-19 both pages say Free, Pro, and Team: public repositories only [G30, G31].
- X9 [WIZ 3.2] sets strict_required_status_checks_policy false; [AU 2.6] needs X up to date. Autonomous needs true (F2).

## Open questions (owner; recommended answer first)

- O1 Merge method: squash (one commit per item on main) or merge commit (keeps the rule commits). Recommended: squash. CLOSED (ROUND3, D4): squash for one item; merge commit for long or shared branches and back-merges.
- O2 Hotfix while Ready to release holds items: release branch from the production tag and a cherry-pick (R5), or release all of main with the hotfix Go. Recommended: R5, because the other items have no Go. CLOSED (ROUND3, D6, corrected): fix on main first, then release branch from the production tag and cherry-pick -x onto it (R5).
- O3 GitLab flow for autonomous: may "main" in the owner rule mean the production branch? Recommended: no; autonomous stays on 2.2.
- O4 Tag pattern for an app without versions: v<yyyy>.<mm>.<dd>.<n> or semver. Recommended: semver when the project has it, else the date form.
- O5 Branch age warning: 1 working day (DORA) or 2 days [G2]. Recommended: 1 day, as a warning only.
- O6 Git flow, OneFlow, GitLab flow, Release Flow in the first version of /setup, or only TBD-PR and GitHub flow. Recommended: only the 2; the others as "works with changes" later.

## Sources (all read on 2026-12-19)

- G1 Paul Hammant, "Trunk Based Development: Introduction", trunkbaseddevelopment.com, (c) 2017-2026, site sha 73c024a9. https://trunkbaseddevelopment.com/ - "short-lived feature branches are used for code-review and build checking (CI), but not artifact creation or publication". PRIMARY.
- G2 Hammant, "Short-Lived Feature Branches", same site. https://trunkbaseddevelopment.com/short-lived-feature-branches/ - "the branch should only last a couple of days". PRIMARY.
- G3 Hammant, "Committing straight to the trunk", same site. https://trunkbaseddevelopment.com/committing-straight-to-the-trunk/ - "teams doing this practice without AI coding agents are likely to be much smaller (say less than 16)". OPINION.
- G4 Hammant, "Branch for release", same site. https://trunkbaseddevelopment.com/branch-for-release/ - "fix it there with a test, watch that be verified by the CI server, then cherry-pick that to the release branch". PRIMARY.
- G5 Hammant, "Release from trunk", same site. https://trunkbaseddevelopment.com/release-from-trunk/ - "Teams with a very high release cadence do not need (and cannot use) release branches at all." PRIMARY.
- G6 Hammant, "Feature flags", same site. https://trunkbaseddevelopment.com/feature-flags/ - "It is important to have CI guard your reasonable expected permutations of flags." PRACTICE with G22.
- G7 DORA (Google Cloud), "Capabilities: Trunk-based development", no date on page. https://dora.dev/capabilities/trunk-based-development/ - "Have three or fewer active branches in the application's code repository." / "Merge branches to trunk at least once a day." EVIDENCE (cites G8, G9).
- G8 Puppet and DORA, 2016 State of DevOps Report, "more than 4,600 technical professionals", p. 31. https://dora.dev/research/2016/2016-state-of-devops-report.pdf - "branches or forks with very short lifetimes (less than a day) ... and less than three active branches in total". EVIDENCE.
- G9 Puppet and DORA, 2017 State of DevOps Report, "3,200 people", pp. 40-41. https://dora.dev/research/2017/2017-state-of-devops-report.pdf - "Teams should avoid keeping branches alive more than a day." EVIDENCE. Older than G10 and G11; not replaced on this point.
- G10 DORA, Accelerate State of DevOps 2024, v2024.3, pp. 38-40. https://dora.dev/research/2024/dora-report/ (local copy processes/agile/dl/dora24) - "an estimated 7.2% reduction for every 25% increase in AI adoption". EVIDENCE.
- G11 DORA, AI Capabilities Model 2025, v2025.1, "Strong version control practices", pp. 36-42 (local copy processes/autonomous/dl/caps.pdf) - "Measure how many active branches you have on your application repositories". EVIDENCE.
- G12 Vincent Driessen, "A successful Git branching model", 2010-01-05, note of reflection 2020-03-05. https://nvie.com/posts/a-successful-git-branching-model/ - "If your team is doing continuous delivery of software, I would suggest to adopt a much simpler workflow (like GitHub flow)". PRIMARY (model); OPINION (advice).
- G13 GitHub Docs, "GitHub flow", no date. https://docs.github.com/en/get-started/using-github/github-flow - "After you merge your pull request, delete your branch." PRIMARY.
- G14 Microsoft Learn, "How Microsoft develops with DevOps", updated 2026-09-04. https://learn.microsoft.com/en-us/devops/develop/how-microsoft-develops-devops - "pull requests must deploy to production for testing before they can merge to the main branch". PRIMARY for Release Flow; not for GitHub flow.
- G15 Edward Thomson, "Release Flow: How We Do Branching on the VSTS Team", Azure DevOps Blog, 2018-04-19. https://devblogs.microsoft.com/devops/release-flow-how-we-do-branching-on-the-vsts-team/ - "When we need to bring hotfixes into production, we cherry-pick those changes from master into the release branch." PRIMARY.
- G16 Microsoft Learn, "Git branching guidance - Azure Repos", updated 2026-05-07. https://learn.microsoft.com/en-us/azure/devops/repos/git/git-branching-guidance - "Keep a high quality, up-to-date main branch." PRIMARY (vendor).
- G17 GitLab, "What is GitLab Flow?", about.gitlab.com, no date. https://about.gitlab.com/topics/version-control/what-is-gitlab-flow/ - "Whenever the 'main' branch is ready to be deployed, users merge it into the production branch and release." PRIMARY (vendor, marketing page).
- G18 GitLab Docs, "Branching strategies", no date. https://docs.gitlab.com/user/project/repository/branches/strategies/ - "Don't implement a strategy that is more complex than your product needs." PRIMARY.
- G19 Adam Ruka, "OneFlow - a Git branching model and workflow", 2017-04-30. https://www.endoflineblog.com/oneflow-a-git-branching-model-and-workflow - "Hotfix branches are cut from the commit that the latest version tag points to." PRIMARY (model); OPINION (fit).
- G20 Rouan Wilsenach, "Ship / Show / Ask", martinfowler.com, 2021-09-08. https://martinfowler.com/articles/ship-show-ask.html - "Code review, or 'Approval', should not be a requirement for a Pull Request to be merged." OPINION.
- G21 Martin Fowler, "Patterns for Managing Source Code Branches", 2020-05-28. https://martinfowler.com/articles/branching-patterns.html - "Keep mainline sufficiently healthy that the head of mainline can always be put directly into production." OPINION; PRACTICE with G1, G16.
- G22 Pete Hodgson, "Feature Toggles (aka Feature Flags)", martinfowler.com, updated 2017-10-09. https://martinfowler.com/articles/feature-toggles.html - release toggles "should generally not stick around much longer than a week or two". PRACTICE with G6.
- G23 GitHub Docs, "About merge methods on GitHub". https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github - "rebasing achieves this by re-writing the commit history on the base branch with new commits." PRIMARY.
- G24 GitHub Docs, "Managing a merge queue". https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue - "available in any public repository owned by an organization, or in private repositories owned by organizations using GitHub Enterprise Cloud"; "The merge_group event is separate from the pull_request and push events." PRIMARY.
- G25 GitHub Docs, "Available rules for rulesets". https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets - "You can require that changes are successfully deployed to specific environments before a branch can be merged." PRIMARY.
- G26 GitHub REST Docs, "Repository rules". https://docs.github.com/en/rest/repos/rules - rule types incl. required_deployments, required_linear_history, merge_queue; target "branch, tag, push"; allowed_merge_methods "merge, squash, rebase". PRIMARY.
- G27 GitHub REST Docs, "Update a repository". https://docs.github.com/en/rest/repos/repos#update-a-repository - delete_branch_on_merge "true to allow automatically deleting head branches when pull requests are merged". PRIMARY.
- G28 GitHub Docs, "About rulesets". https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets - read 2026-12-20: "for customers on GitHub Team and GitHub Enterprise plans." (The quote of 2026-12-19, "available in public repositories with GitHub Free ... and in public and private repositories with GitHub Pro, GitHub Team, and GitHub Enterprise Cloud", is no longer on the page.) Design rule (common/github-plans-fact.md, with "GitHub's plans" https://docs.github.com/en/get-started/learning-about-github/githubs-plans and "About protected branches" https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): a ruleset where setup reads it back as available; else classic branch protection (public: Free; private: Pro or Team); else SOFT. PRIMARY.
- G29 GitHub Docs, "About protected branches". https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches - "Actors may only be added to bypass lists when the repository belongs to an organization." PRIMARY.
- G30 GitHub Docs, "Deployments and environments". https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments - "If you are on a GitHub Free, GitHub Pro, or GitHub Team plan, required reviewers are only available for public repositories." PRIMARY.
- G31 GitHub Docs, "Managing environments for deployment". https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments - "other deployment protection rules, such as a wait timer or required reviewers, are only available for public repositories". PRIMARY.
- G32 GitHub Docs, "Automatically merging a pull request". https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request - "Auto-merge is disabled if someone without write permissions pushes new changes to the head branch". PRIMARY.
- G33 GitHub Docs, "Reverting a pull request". https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request - "Reverting a merged pull request creates a new pull request that reverts the original merge commit." PRIMARY.
- G34 Git, "git-revert", last updated in 2.54.0 (2026-04-20). https://git-scm.com/docs/git-revert - "Reverting a merge commit declares that you will never want the tree changes brought in by the merge." PRIMARY.
- G35 GitLab Docs, "Merge methods". https://docs.gitlab.com/user/project/merge_requests/methods/ - "A fast-forward merge is only possible when the target branch (such as main) has not diverged". PRIMARY.
- G36 GitLab Docs, "Merge trains". https://docs.gitlab.com/ci/pipelines/merge_trains/ - "Tier: Premium, Ultimate". PRIMARY.
- G37 GitLab Docs, "Deployment approvals". https://docs.gitlab.com/ci/environments/deployment_approvals/ - "By default, the user who triggers a deployment pipeline can't also approve the deployment job." Tier Premium, Ultimate. PRIMARY.
- G38 GitLab Docs, "Protected environments". https://docs.gitlab.com/ci/environments/protected_environments/ - "Tier: Premium, Ultimate". PRIMARY.
- G39 GitLab Docs, "Protected tags". https://docs.gitlab.com/user/project/protected_tags/ - "Prevent accidental update or deletion once created." Tier Free. PRIMARY.
- G40 GitLab Docs, "Merge request approval settings" and "Merge request approval rules". https://docs.gitlab.com/user/project/merge_requests/approvals/settings/ - "By default, the creator of a merge request (author) cannot approve it." Tier Premium, Ultimate. PRIMARY.
- G41 Microsoft Learn, "Set and manage branch policies", updated 2026-11-09. https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies - "Prohibit the most recent pusher from approving their own changes"; "Limit merge types". PRIMARY.
- G42 Microsoft Learn, "Pipeline deployment approvals", updated 2026-12-03. https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals - "Specify if you want to permit or restrict approvers from approving their own runs". PRIMARY.
- G43 Mermaid, "Gitgraph Diagrams". https://mermaid.js.org/syntax/gitgraph.html - cherry-pick: "the parent" is mandatory for a merge commit. PRIMARY.

## UNVERIFIED (no rule of this file depends on these)

- U1 GitLab flow hotfix rule "upstream first" (fix in main, then cherry-pick downstream): not on the GitLab pages read [G17, G18]; the old docs page gives 404.
- U2 That a ruleset with approval count 0 still requires a code owner on owned paths [WIZ 3.2]: not on the pages read.
- U3 GitLab default of "remove all approvals when commits are added": the fetched text says "By default, an approval on a merge request is removed when you add more changes after the approval" [G40], but the setting name suggests an opt-in. Setup reads it back.
- U4 That the GitHub Actions app can be the bypass actor of a tag ruleset in a given organization: [G25] says bypass "can be users with certain roles, specific teams, or GitHub Apps"; setup must read it back.
- U5 The research behind "Two reviewers is an optimal number" [G16]: the paper was not read.
- U6 Azure DevOps tag protection and the GitLab merge train sha behaviour: not researched.
- U7 That an environment deployment branch policy for the item branch pattern plus required_deployments works for a PR head in variant A: each part is documented [G25, G30]; the combination needs the dry-run PR of [WIZ V8].
- U8 Branch names with "/" in a gitGraph: not documented [G43]; the diagrams use "-".
