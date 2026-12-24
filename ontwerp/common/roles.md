# The role catalogue (shared by the 5 work processes)

Date: 2026-12-19. Status: design (work folder, no repository change). Related files: backlog-process.md, handover.md, common.md (same folder).
What this file is: one definition of each role, what the role does before the hand-over, at the hand-over, and in each stage of delivery, which steps an agent does for the role, which decisions stay with the person, and which plugin skills serve the role. A role is a set of tasks, not a job title: one person can have more than one role (a "hat", section 4). Each process.json names its roles with its own ids; section 5 maps them to this catalogue (field "catalogue" of each role).
Owner rule (2026-12-19): a named person makes each decision and approval; agents prepare, do, and check. In the process "autonomous" a person acts only at the intake and at the last check before production.

Strength marks: PRIMARY (an official definition), EVIDENCE (a measured study), PRACTICE (2 or more independent sources), OPINION (one author), REPO and REPO-PLAN (files read on 2026-12-19), DESIGN (a decision of this file). Sources: section 6. Not verified: section 7.

Stages (the /flow plan): Intake, Know, Story (these 3 are the backlog process), then the hand-over, then Design, Build, Verify, Release, Learn. Stop ids P1-P15: common.md J2. "(planned)" = the skill is in the /flow plan or the work-process plan and does not exist in the repository; all other skills exist (plugins/ of commit 5cd3600).

## 1. The roles in one table

| Role (catalogue id) | Purpose in one sentence | Definition source |
|---|---|---|
| Product Owner (product-owner) | Decides what is built and in which order, to get the most value from the work of the team. | PRIMARY [SG20] "The Product Owner is accountable for maximizing the value of the product resulting from the work of the Scrum Team." |
| Business Analyst (business-analyst) | Turns a need into rules and examples that a team can build and test. | PRIMARY [BABOK] business analysis is "The practice of enabling change in the context of an enterprise by defining needs and recommending solutions"; [SFIA REQM] "Managing requirements through the entire delivery and operational lifecycle." |
| Product Manager (product-manager) | Finds which problems are worth solving, with evidence, and owns the outcome of the product over its life. | PRIMARY [SFIA PROD] "Managing and developing products or services throughout their full lifecycle"; OPINION [SVPG] "Deep customer knowledge is what informs the decisions." |
| UX Designer (ux-designer) | Designs how a user reaches the goal: the flow, the screens, and each state. | PRIMARY [SFIA HCEV] "Producing design concepts and prototypes for user interactions and experiences of a product, system or service."; OPINION [NNG] the scope of user experience |
| Software Engineer, backend and frontend (software-engineer) | Builds the change with its tests, and is the accountable person of a pulled item. | PRIMARY [SFIA PROG] "Developing software components to deliver value to stakeholders."; [SG20] Developers are accountable for "Instilling quality by adhering to a Definition of Done;" |
| Tech Lead / Architect (tech-lead) | Keeps the design of the system sound and owns the technical decisions that are hard to change. | PRIMARY [SFIA ARCH] "Developing and communicating a multi-dimensional solution architecture to deliver agreed business outcomes."; OPINION [FOW] "Architecture is about the important stuff. Whatever that is." |
| Test Engineer (test-engineer) | Designs and runs tests to find defects and to show what the product does. | PRIMARY [ISTQB 1.4.5] "The testing role takes overall responsibility for the engineering (technical) aspect of testing."; [SFIA TEST] |
| QA Engineer (qa-engineer) | Improves the process so that defects do not happen: the quality gates, the Definition of Done, and the measures. | PRIMARY [ISTQB 1.2.2] "QA is a process-oriented, preventive approach that focuses on the implementation and improvement of processes."; [SFIA QUAS] |
| Security Engineer (security-engineer) | Finds and reduces security risk in the design and in the code. | PRIMARY [SFIA SCTY] "Defining and operating a framework of security controls and security management strategies."; [SSDF] secure development practices "that can be integrated into each SDLC implementation" |
| DevOps / Platform Engineer (devops-engineer) | Builds and keeps the path from a commit to production (CI, environments, pipeline) as a service for the developers. | PRIMARY [SFIA DEPL] "Transitioning software from development to live usage, managing risks and ensuring it works as intended."; [CNCF] "Platform teams are responsible for the interfaces to and experiences with platform capabilities" |
| Release Manager (release-manager) | Decides if and when a set of merged changes goes to production, on the evidence. | PRIMARY [SFIA RELM] "Managing the release of new and updated services into production, ensuring alignment with business objectives" |
| SRE / Operations (sre) | Keeps the service reliable in production and leads the answer to an incident. | PRIMARY [SRE] "an SRE team is responsible for the availability, latency, performance, efficiency, change management, monitoring"; [SFIA USUP] "Coordinating responses to a diverse range of incidents to minimise negative impacts and quickly restore services." |
| Scrum Master / Flow Lead (flow-lead) | Keeps the process working and improving: the events, the flow of work, and the removal of blockers. | PRIMARY [SG20] "The Scrum Master is accountable for establishing Scrum as defined in the Scrum Guide."; PRIMARY for Kanban [EKC] the Service Delivery Manager "is responsible for the flow of work in delivering selected items to customers" |
| Technical Writer (technical-writer) | Makes the documentation that users and developers need: correct, and easy to find. | PRIMARY [SFIA INCA] "Planning, designing and creating content that meets user-centred and organisational needs"; PRACTICE [WTD] |

## 2. Test Engineer and QA Engineer are 2 different roles

PRIMARY [ISTQB 1.2.2]: "While people often use the terms “testing” and “quality assurance” (QA) interchangeably, testing and QA are not the same." Testing: "Testing is a product-oriented, corrective approach". QA: "QA is a process-oriented, preventive approach". And: QA "is the responsibility of everyone on a project."

| | Test Engineer | QA Engineer |
|---|---|---|
| Looks at | The product: this item, this build | The process: how each item is made and checked |
| Question | "Does it do what the rule says, and what else does it do?" | "Why could this defect get this far, and which check stops the next one?" |
| Output | Test cases, held-back tests, exploratory notes, defects as bug items | The ready contract and the Definition of Done as checks, quality gates in CI, the quality report of a release, actions for the retrospective |
| In this design | A view in refine (before the hand-over) and a set of steps in Build and Verify | The owner of the checks (readycheck.py, the gates), not of a decision on one item |

Related names. Test Analyst and Technical Test Analyst are ISTQB Advanced Level names for the testing role. A Test Automation Engineer designs and builds the test automation [TAE]: "Design and develop (new or modified) test automation solutions that meet technical needs". [ISTQB 1.4.5] also names a test management role, which "takes overall responsibility for the test process, test team and leadership of the test activities"; in Agile work "some of the test management tasks may be handled by the Agile team". Independence: [ISTQB 1.5.3] "A certain degree of independence makes the tester more effective at finding defects"; this design gets it from a fresh agent (held-back tests, the reviewer) and from a reviewer who is not the author.

## 3. Each role: backlog part, hand-over, delivery, agent and person, skills

Format of each block: Backlog (Intake, Know, Story) / Hand-over / Delivery (Design, Build, Verify, Release, Learn) / Agent does / Person decides / Skills / Names in the processes.

### 3.1 Product Owner
- Backlog: confirms the route and the goal (P1); answers the open product questions in one message (P2); orders Backlog and Ready. [SG20] "Creating and clearly communicating Product Backlog items;" and "Ordering Product Backlog items; and,". The PO can let others do the work [SG20] "The Product Owner may do the above work or may delegate the responsibility to others."
- Hand-over: the only approver. Types "ready <key>" (P3), or "change", "split", "park", "remove". One named person [SG20] "The Product Owner is one person, not a committee."
- Delivery: Design and Build: answers the product questions of the developers (a questions comment; handover.md section 4). Release: is told; can be the release approver in a small team. Learn: reads the measure; accepts a Learn finding as an item (P15). Each stage: only the PO cancels an item (P14); review and retro (P13).
- Agent does: the draft of each item, the refine pass, the questions with a recommended answer, the duplicate check, the push.
- Person decides: goal and route, each product answer, ready, split, park, remove, the order.
- Skills: product-flow:to-backlog, user-story, bug-item, feature, epic, refine, backlog-push, product-goal, prototype.
- Names: kanban "SRM" (Service Request Manager: [EKC] "Alternative names for the role are Product Manager, Product Owner, and Service Manager."); autonomous "requester"; role id po in each process.json.

### 3.2 Business Analyst
- Backlog: does steps 3 to 6 of backlog-process.md: reads the current rules and behaviour, writes rules and examples, the rows below, at, and above each limit, the Gherkin spec, and the questions to the PO (REPO-PLAN section 4, row "Business analyst").
- Hand-over: prepares the P3 message and checks the contract. Does not approve: the BA made the item.
- Delivery: after a return (handover.md section 4) the BA changes the item in a new refine pass. Else none.
- Agent does: almost all of it. REPO shared/refine.md: "You act as a business analyst (BA). The product owner (PO) decides."
- Person decides: nothing alone. In mode "po-ba" the person with this role checks the draft of the agent before it goes to the PO.
- Skills: product-flow:refine, user-story, bug-item, example-mapping, to-backlog.
- Names: no process has a BA role id: the BA is a hat of the PO or of the agent (mode "one"), or a second person (mode "po-ba").

### 3.3 Product Manager
- Backlog: for an epic, a new product, or a spike: the outcome and its measure, the opportunities with evidence, the riskiest assumption, the cheapest test, and the Verdict go, clarify, or kill (REPO-PLAN section 4, row "Product manager"). For a small item: no task.
- Hand-over: none. A parent (epic, feature) is not handed over; its children are.
- Delivery: Learn: reads the measure after the release and proposes the next step.
- Agent does: research, the opportunity list, the prototype. Person decides: the Verdict ("verdict <key> go, clarify, or kill"), the appetite.
- Skills: product-flow:product-goal, to-backlog, epic, prototype; operate (planned).
- Names: none in the processes. It is a hat of the PO. Note: Scrum has no product manager role [SG20]; [SVPG] (OPINION) treats product management as the job and product owner as a role in it.

### 3.4 UX Designer
- Backlog: only for a request with a screen change: a throwaway prototype for one product question before the backlog exists (product-flow:prototype). The reviewer sets "UI work: yes" on the item (contract line H6).
- Hand-over: no approval. The signal "UI work: yes" tells the pull that stop P6 applies. The design itself is NOT part of the contract.
- Delivery: Design: the design spec, the mockups of each state, and the state examples for the PO; the designer approves ("design <key>", stop P6). Build: answers questions on the design. Verify: the UX review of the built screens at 3 widths with axe-core. Learn: usability findings as items.
- Agent does: the ux-designer agent makes the design spec, the mockups, the prototype, and the review. Person decides: the approval of the design (P6); the severity of a finding.
- Skills: ux-design:ux-design, ux-review, ux-prototype, ux-states, ux-patterns, ui-craft, brand-rules, web-accessibility, ux-setup, figma, openpencil, claude-design.
- Names: role id designer (kanban, scrum-ai, scrumban, agile); none in autonomous (new UX is not eligible there).

### 3.5 Software Engineer (backend, frontend)
- Backlog: gives the development view in refine when backlog.amigos = people. In Scrum the Developers size the items [SG20] "The Developers who will be doing the work are responsible for the sizing."; scrum-ai asks that "Size:" line at Sprint Planning.
- Hand-over: receives the item with the package of handover.md section 3, and pulls it by the rule of the process. Can send it back: "return <key> <reason>".
- Delivery: Design: answers Grill 2 (technical questions) and approves the plan (P5). Build: the agent builds test first, one rule at a time; the engineer approves a lock of a high-risk rule (P8). Verify: reads the final report and types "pr <key>" (P9); handles the review comments; reviews the pull request of another engineer (P10, never the own one). Release and Learn: none.
- Backend: the server code and data. Frontend: the screens from the approved design, each state with its test, accessibility while building.
- Agent does: the plan, the tests, the code, the proof (suite, held-back tests, mutation check), the docs of the change, the fix rounds. Person decides: the plan, "pr", "return", and the approval of a pull request as a reviewer. The agent never merges and never approves (common.md L4).
- Skills: dev-flow:build, review-comments; dev-team:deliver-story, process-review, story-intake (agents senior, medior, medior-large); dev-stack: csharp, aspnetcore, efcore, api-design, and the other stack skills; frontend-stack: angular, modern-web, web-security, webmcp; test-stack:dotnet-testing.
- Names: member (kanban), dev (scrum-ai, scrumban, agile), reviewer (the same role as a hat); in autonomous the delivery agent does these steps and no person has the role.

### 3.6 Tech Lead / Architect
- Backlog: gives technical facts for Know on large work. The reviewer sets "Architecture signal: yes" (contract line H6). Not an approver of an item.
- Hand-over: none. The signal tells the pull that stop P7 applies.
- Delivery: Design: the options, the ADR, and the acceptance of the design ("design <key>", stop P7); the plan gate on large work. Build and Verify: review of the core. Learn: each repeated miss becomes a rule or a check. OPINION [FOW]: the architect as a guide, "A guide is a more experienced and skillful team member who teaches other team members to better fend for themselves".
- Agent does: the design draft with at least 2 options, the challenger review, the ADR text. Person decides: the accepted option, a new package or service, the acceptance of the design.
- Skills: dev-docs:doc-adr; dev-team:team-decisions, senior-practice (agent senior); dev-stack:api-design; dev-setup:setup; tech-design (planned).
- Names: tech_lead (kanban, scrum-ai, scrumban, agile); process_owner (autonomous).

### 3.7 Test Engineer
- Backlog: the test view in refine: a scenario below, at, and above each limit, each word with 2 meanings, each missing value (REPO shared/refine.md step 2). A fresh sub-agent gives this view; a person joins when backlog.amigos = people.
- Hand-over: none as a decision. The view is inside the contract (lines H1, H2).
- Delivery: Design: a test technique per rule in the plan. Build: the held-back tests by a writer who did not build. Verify: an exploratory session with a charter on large work; a defect becomes a bug-item draft, a spec gap becomes a PO question; the tester fixes nothing (REPO-PLAN section 4, row "Test engineer"). Learn: a test per class of escaped defect.
- Agent does: the review in refine, the held-back tests, the mutation check, the session notes. Person decides: which risk gets a session by a person; with the PO, if a defect blocks the release.
- Skills: test-stack:dotnet-testing, playwright, reqnroll; dev-flow:build (step prove); product-flow:bug-item, example-mapping; quality-check (planned).
- Names: none in the processes: a hat of a developer or of an agent.

### 3.8 QA Engineer
- Backlog: owns the ready contract as a set of checks (which lines, which script), and proposes a change of it at the retrospective. Does not judge one item.
- Hand-over: keeps readycheck.py true to handover.md. No decision at the hand-over.
- Delivery: Design: the test strategy of an epic (levels, environments, data). Verify: each quality gate is a CI job that can fail. Release: the quality report of a release and one advice line "go" or "no-go"; the release approver decides. Learn: escaped defects, flaky tests, and review data for the retrospective.
- Agent does: the reports and the gate scripts. Person decides: a change of a gate (by a pull request, stop P13).
- Skills: dev-stack:dotnet-analyzers; dev-setup:setup; work-process:cycle, mode retro (planned); quality-check report (planned).
- Names: none in the processes: a hat of the tech lead or the flow lead. [ISTQB 1.2.2]: QA "is the responsibility of everyone on a project."

### 3.9 Security Engineer
- Backlog: the security signal and the risk class of the item. In autonomous a high risk class makes the item not eligible (comparison.md, row "Do not choose when").
- Hand-over: none. The signal is on the item.
- Delivery: Design: the threat list and one requirement per accepted threat, as a check in spec.md; each open risk is accepted by a named person. Verify: one security review of the full diff by a fresh agent; 0 open Critical or High findings. Learn: an incident becomes a rule.
- Agent does: the threat draft, the review. Person decides: the acceptance of a risk; the severity when the agent and the developer do not agree.
- Skills: dev-stack:secure-coding; frontend-stack:web-security; dev-team agent security-reviewer; tech-design, lens threats (planned).
- Names: none as a person role in the processes; review_agent in autonomous does the review steps.

### 3.10 DevOps / Platform Engineer
- Backlog: none per item. Upgrades and pipeline work enter as chores.
- Hand-over: makes the proofs HARD: branch protection, required checks, and the environment approval that setup reads back (common.md A2).
- Delivery: Build: the same commands local and in CI. Verify: the pull request, the CI wait, a read-only look at a failed run. Release: the pipeline builds once and deploys per environment, with a rollback job. The agent never deploys to production.
- Agent does: pipeline files as a change in a pull request, the triage note. Person decides: the admin acts on the host (setup stop W2), the production credentials.
- Skills: dev-setup:setup; dev-stack:aspire, dotnet-observability, secure-coding (containers, CI workflow); work-process:process-setup (planned).
- Names: automation (scrum-ai, scrumban) and ci (autonomous) are the machines that this role keeps; no person role id. EVIDENCE [DORA24] (report of 2024): with an internal developer platform "individuals were 8% more productive"; the report is a survey, and this file did not read its sample table.

### 3.11 Release Manager
- Backlog and hand-over: none.
- Delivery: Release: sees the release record (the items, the notes, the flags, the rollback steps, the post-deploy check) and decides "go", "no-go", or "rollback" (stop P11; A2 in autonomous). Learn: the change fail rate.
- Agent does: the release record, the notes, the change record. Person decides: the Go. The agent stops there (REPO-PLAN section 4, row "Release manager").
- Skills: dev-docs:doc-changelog; prepare-release (planned); dev-build:release-plugin (for this marketplace only).
- Names: release_approver in each process.
- Contradiction to know. DORA (2019 State of DevOps research, as its capability page says) [DORA-CA]: "DORA’s research shows that these approaches have a negative impact on software delivery performance." (on approval by an external body) and "Use peer review to meet the goal of segregation of duties". The owner rule asks for a named person at the last check before production. Both hold in this design: the Go is one named person of the team, with a prepared evidence package, batched per release; it is not an external board, and the peer review (P10) is the control on the code.

### 3.12 SRE / Operations
- Backlog: brings incidents and reliability work. For a hotfix, decides "expedite <key>" as incident owner (stop P12).
- Hand-over: owns the one exception, expedite (handover.md section 5).
- Delivery: Release: with the release approver, the rollback after a red post-deploy check (common.md D). Learn: the postmortem, with actions as items; the service levels and the alerts. PRIMARY [SRE] "SRE is what happens when you ask a software engineer to design an operations team".
- Agent does: read-only diagnosis, the timeline, the postmortem draft. Person decides: expedite, rollback (a person or the pipeline rolls back, never the agent).
- Skills: dev-stack:dotnet-observability; dev-docs:doc-howto (runbooks); product-flow:bug-item (hotfix form); operate (planned).
- Names: incident_owner (kanban, scrumban, agile); the release approver has this hat in scrum-ai; autonomous hands an incident over.

### 3.13 Scrum Master / Flow Lead
- Backlog: watches the Refining limit and the Ready level; leads the replenishment or the planning. No product decision.
- Hand-over: none. With the team, owns the numbers of backlog-process.md section 9 (a change is stop P13, by a pull request).
- Delivery: the daily board brief, the blocked items, the work in progress, the review and the retrospective.
- Agent does: the board brief, the metrics, the list of what waits for a person. Person decides: a change of a policy or a limit, with the team.
- Skills: work-process:board, cycle, process-setup (all planned); dev-setup:setup.
- Names: sm (scrum-ai); sdm (kanban: [EKC] "Alternative names for this role are Flow Manager, Delivery Manager, or even Flow Master."); flow_lead (scrumban); the rotating facilitator of team (agile); process_owner (autonomous).

### 3.14 Technical Writer
- Backlog: on request, the words of a screen (UI text) for an item with UI work. Else none.
- Hand-over: none.
- Delivery: Build: the docs that the change makes old. Verify: the doc check. Release: one release note per item, and the changelog. Learn: a doc gap becomes an item.
- Agent does: the writing, with the checker. Person decides: what is published to users, when the project asks for that check.
- Skills: dev-docs:doc-readme, doc-howto, doc-tutorial, doc-reference, doc-explanation, doc-adr, doc-changelog, doc-code-comments, doc-ui-text, update-docs.
- Names: none in the processes: a hat of the developer or of an agent. PRACTICE [WTD] "A documentarian is someone who cares about documentation and communication in the software industry, regardless of job title."

### 3.15 Who decides at which stop

| Stop (common.md J2) | Role |
|---|---|
| P1 intake and goal, P2 open questions, P3 ready, P14 cancel or remove, P15 Learn findings | Product Owner |
| P4 planning or replenishment | Product Owner (order), Software Engineers (selection); led by the Flow Lead |
| P5 plan gate, P8 lock approval, P9 final gate | Software Engineer |
| P6 UX approval | UX Designer |
| P7 technical design acceptance | Tech Lead / Architect |
| P10 merge review | Software Engineer as reviewer (not the author) |
| P11 Go | Release Manager |
| P12 incident decision | SRE / Operations (incident owner) |
| P13 review and retrospective | Product Owner (outcome), Flow Lead with the team (process) |
| No stop of their own | Business Analyst, Product Manager (the Verdict of a spike or an epic is P3 or P15 of the PO hat), Test Engineer, QA Engineer, Security Engineer (the acceptance of a risk is part of P7), DevOps / Platform Engineer (setup stops W1, W2), Technical Writer |

## 4. Hats: which roles one person often has

Sources that one person can have more than one role: PRIMARY [SG20] "Scrum Teams are cross-functional, meaning the members have all the skills necessary to create value each Sprint."; PRIMARY [ISTQB 1.4.5] "Different people may take on these roles at different times."; PRIMARY [ISTQB 1.5.2] "any team member with the necessary knowledge and skills can perform any task, and everyone is responsible for quality." The table itself is DESIGN, made from the 5 process files and common.md E; it is a proposal for setup, not a fact about teams.

| Team | Person | Hats |
|---|---|---|
| Solo (1 person) | the one person | All hats. Agents give the second view: the reviewer in refine, the held-back tests, the review agent in CI, the security review. This is "the weaker check" (common.md E5), and the Go of the person is the human check. |
| 2 to 3 people | A | Product Owner + Business Analyst + Product Manager; often Release Manager |
| | B | Software Engineer + Tech Lead + DevOps; reviewer of C |
| | C | Software Engineer + Test Engineer + incident owner (SRE); reviewer of B |
| | by turns | Flow Lead; QA Engineer (at the retrospective) |
| | an agent, with a named person for each decision | UX Designer (the approval P6 by A or by an outside designer), Security Engineer, Technical Writer |
| 4 to 9 people | separate | Product Owner; UX Designer; Tech Lead; the Software Engineers; a Test Engineer when the product risk asks for it |
| | combined | Business Analyst with the PO or a developer; Flow Lead with a developer; Release Manager with the Tech Lead or the PO; SRE and DevOps with 1 or 2 developers; QA Engineer with the Tech Lead |

Limits on a hat (each from a rule of the processes):
1. The reviewer of a pull request is not its author (common.md A2). A solo project has no such person and uses the path of common.md E.
2. The person who approves an item (PO) is not an agent, and in mode "po-ba" is not the BA who made it (handover.md section 1).
3. The person who gives the Go is named in the project (release approver). This person can be the PO.
4. The person who accepts an open security risk is named in the design record.
5. A product decision has one owner, the PO; a technical decision has one owner, the developer or the tech lead (REPO shared/po-questions.md).

## 5. The role ids of the 5 process files, mapped to the catalogue

| Process | Role id | Name in the process file | Catalogue role |
|---|---|---|---|
| kanban | po | Service request manager (product owner hat) | product-owner |
| kanban | sdm | Service delivery manager (flow manager hat; can be the tech lead or a member) | flow-lead |
| kanban | member | Team member (developer; the accountable person of a pulled item) | software-engineer |
| kanban | reviewer | Reviewer (a person who is not the author of the pull request) | software-engineer (reviewer hat) |
| kanban | release_approver | Release approver (named in the process section) | release-manager |
| kanban | team | Kanban system members (all people of the team) | all people of the team |
| kanban | agent | Claude Code agent session | agent |
| kanban | incident_owner | Incident owner (named per incident; default the on-call member) | sre (incident owner hat) |
| kanban | designer | Designer (hat; gate inside In progress when UI work exists) | ux-designer |
| kanban | tech_lead | Tech lead (hat; gate inside In progress when a design record exists) | tech-lead |
| scrum-ai | po | Product Owner (one named person) | product-owner |
| scrum-ai | sm | Scrum Master (named person; may be a Developer in a small team) | flow-lead (Scrum Master) |
| scrum-ai | dev | Developer (the named, accountable developer of an item) | software-engineer |
| scrum-ai | reviewer | Reviewer (a Developer or code owner who did not start the agent run) | software-engineer (reviewer hat) |
| scrum-ai | designer | Designer (named person, when the item has UI work) | ux-designer |
| scrum-ai | tech_lead | Tech lead (named person; may be a Developer) | tech-lead |
| scrum-ai | release_approver | Release approver (named person; also the incident owner for an expedite item) | release-manager; also sre (incident owner hat) |
| scrum-ai | stakeholder | Key stakeholders | stakeholder (not in the catalogue) |
| scrum-ai | agent | AI agent (Claude Code session or subagent) | agent |
| scrum-ai | automation | Automation (CI, tracker automation, hook scripts) | automation (kept by the devops-engineer) |
| scrumban | po | Product owner | product-owner |
| scrumban | flow_lead | Flow lead (Scrum Master hat; may be the PO or a developer in a small team) | flow-lead |
| scrumban | dev | Developer (the accountable person for one item) | software-engineer |
| scrumban | reviewer | Code reviewer (a person who is not the author or the requester) | software-engineer (reviewer hat) |
| scrumban | designer | Designer (hat) | ux-designer |
| scrumban | tech_lead | Tech lead (hat) | tech-lead |
| scrumban | release_approver | Release approver (named in '## Release') | release-manager |
| scrumban | incident_owner | Incident owner (hat for a hotfix) | sre (incident owner hat) |
| scrumban | agent | Claude Code agents (main session and sub-agents) | agent |
| scrumban | automation | Host and tracker automation (CI, branch rules, environment rules, board automations) | automation (kept by the devops-engineer) |
| scrumban | stakeholder | Stakeholder (user or customer who gives feedback at the Cycle Review) | stakeholder (not in the catalogue) |
| agile | po | Product Owner (the customer voice; one named person) | product-owner |
| agile | dev | Developer (a named person; assignee of agent work) | software-engineer |
| agile | reviewer | Reviewer (a Developer who is not the PR author) | software-engineer (reviewer hat) |
| agile | release_approver | Release approver (named at setup; may be the PO) | release-manager |
| agile | incident_owner | Incident owner (default: the release approver) | sre (incident owner hat) |
| agile | designer | Designer (only for UI work) | ux-designer |
| agile | tech_lead | Tech lead (only for an architecture signal) | tech-lead |
| agile | team | Team (all people; one person facilitates, by rotation) | all people of the team; the facilitator has the flow-lead hat |
| agile | agent | AI agent (Claude Code session or subagent) | agent |
| autonomous | po | Requester (intake owner; product owner hat) | product-owner (this process names the person requester) |
| autonomous | release_approver | Release approver (last check before production) | release-manager |
| autonomous | process_owner | Process owner (tech lead hat) | tech-lead; also flow-lead |
| autonomous | agent | Delivery agent (headless Claude Code under the bot identity) | agent (does the software-engineer steps) |
| autonomous | review_agent | Review agent (fresh context, read-only tools, own CI job) | agent (does the reviewer, test-engineer, and security-engineer steps) |
| autonomous | ci | CI/CD server and host rules | automation (kept by the devops-engineer) |

Changes of ids in the alignment "ALIGN: handover": kanban srm -> po, autonomous requester -> po (the names of the roles stay). Reason: the shared transitions name the role id po, and the JSON text of those transitions must be equal in the 5 files.

## 6. Sources (read on 2026-12-19)

| Id | Source | Version or date | Used for |
|---|---|---|---|
| SG20 | Schwaber, Sutherland, The Scrum Guide. https://scrumguides.org/scrum-guide.html | November 2020 | Product Owner, Scrum Master, Developers; cross-functional teams |
| EKC | David J. Anderson, Andy Carmichael, Essential Kanban Condensed (Lean Kanban University Press). Local copy processes/autonomous/pdf/ekc_en.pdf | 2016 | Service Request Manager, Service Delivery Manager. Note: the Official Guide to the Kanban Method v2.1 (November 2026) does not contain these 2 role names (text search of the local copy), so this older book is the source. |
| ISTQB | ISTQB, Certified Tester Foundation Level Syllabus. https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf | v4.0.1, 2024-09-15 | Sections 1.2.2 (testing and QA), 1.4.5 (roles in testing), 1.5.2 (whole team approach), 1.5.3 (independence of testing) |
| TAE | ISTQB, Certified Tester Advanced Level Test Automation Engineering. https://istqb.org/certifications/certified-tester-advanced-level-test-automation-engineering-ctal-tae-v2-0/ | v2.0 | Test Automation Engineer |
| BABOK | IIBA, about the BABOK Guide. https://www.iiba.org/career-resources/a-business-analysis-professionals-foundation-for-success/babok/ | BABOK Guide v3 | The definition of business analysis |
| SFIA | SFIA Foundation, SFIA 9 skill pages. https://sfia-online.org/en/sfia-9/all-skills-a-z | SFIA 9 (current standard) | PROD, BUSA ("Investigating business situations to define recommendations for improvement action."), REQM, HCEV, PROG, SWDN, ARCH, TEST, NFTS, QUAS, SCTY, RELM, DEPL, ITOP, USUP, INCA, DEMG. SFIA 9 has no skill named site reliability engineering (A-Z page). |
| SVPG | Marty Cagan, Product Manager vs. Product Owner. https://www.svpg.com/product-manager-vs-product-owner/ | 2011-12-06 | Product manager (OPINION) |
| NNG | Don Norman, Jakob Nielsen, The Definition of User Experience (UX). https://www.nngroup.com/articles/definition-user-experience/ | 1998-08-08 | "User experience" encompasses all aspects of the end-user's interaction with the company, its services, and its products. |
| FOW | Martin Fowler, Who Needs an Architect? (IEEE Software). https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf | 2003 | Architect and tech lead (OPINION) |
| SSDF | NIST SP 800-218, Secure Software Development Framework (SSDF) Version 1.1 (Souppaya, Scarfone, Dodson). https://csrc.nist.gov/pubs/sp/800/218/final | February 2022 | "a core set of high-level secure software development practices that can be integrated into each SDLC implementation." |
| SRE | Benjamin Treynor Sloss, chapter 1 "Introduction", in Site Reliability Engineering (Google). https://sre.google/sre-book/introduction/ | 2016 (copyright 2017) | SRE |
| CNCF | CNCF TAG App Delivery, Platforms White Paper. https://tag-app-delivery.cncf.io/whitepapers/platforms/ | v1.0 (file name), no date on the page | "A platform for cloud-native computing is an integrated collection of capabilities" |
| TT | Team Topologies, Key Concepts. https://teamtopologies.com/key-concepts | no date on the page | "Platform team: a grouping of other team types that provide a compelling internal product" |
| DORA24 | DORA, Accelerate State of DevOps Report 2024. Local copy processes/autonomous/dl/dora2024.pdf | 2024 | "Platform engineering is a sociotechnical discipline where engineers focus on the intersection of social interactions between different teams and the technical aspects of automation" |
| DORA-CA | DORA, capability "Streamlining change approval". https://dora.dev/capabilities/streamlining-change-approval/ | page updated 2025-10-30 | The Go and peer review (the page cites the 2019 State of DevOps research; no sample size on the page) |
| WTD | Write the Docs, Documentarians. https://www.writethedocs.org/documentarians/ | no date on the page | Technical writer |
| REPO, REPO-PLAN | shared/refine.md; shared/po-questions.md; the folders plugins/*/skills and plugins/*/agents (commit 5cd3600); round2/plans/plan-final-v2.md section 4 | 2026-12-19 | The steps per role and the names of the skills |

## 7. UNVERIFIED (nothing in this file builds on these)

- UNVERIFIED: the ITIL 4 purpose of the practice "release management". The Axelos page gave no text on 2026-12-19. The Release Manager is defined from SFIA 9 (RELM).
- UNVERIFIED: the definition of software engineering in the SWEBOK Guide (IEEE Computer Society). The page gave HTTP 403. The Software Engineer is defined from SFIA 9 (PROG) and the Scrum Guide.
- UNVERIFIED: the sample size of the 2019 State of DevOps research behind [DORA-CA], and the sample of the 2024 report behind [DORA24].
- UNVERIFIED: that a Scrum Master can also be a Developer of the same team. The scrum-ai process file says so; this file did not read that sentence in the Scrum Guide.
- UNVERIFIED: the hats table of section 4 as a description of real teams. It is a proposal.
