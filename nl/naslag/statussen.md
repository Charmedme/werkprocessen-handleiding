---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Statussen per werkproces
---

# Statussen per werkproces en tracker

> **In het kort**
>
> * Kies hieronder je werkproces. Elke sectie toont alleen de kolommen van dat proces.
> * Per kolom zie je hoe de status heet in je tracker. De kolommen Backlog, Refining en Ready zijn in elk werkproces gelijk.
> * De tabellen houden de namen van de trackers zoals de tracker ze noemt, ook als die Engels zijn.

Elk [werkproces](begrippen.md#werkproces) heeft een [bord](begrippen.md#bord) met [kolommen](begrippen.md#kolom). Je [tracker](begrippen.md#tracker) kent die kolommen niet vanzelf. Daar heet een kolom een status, of een combinatie van een status en iets anders. Op deze pagina zoek je op hoe een kolom in jouw tracker heet.

Kies je werkproces: [Kanban](#kanban) · [Scrum met AI](#scrum-met-ai) · [Scrumban](#scrumban) · [Standaard Agile](#standaard-agile) · [Autonoom](#autonoom)

## Wat de wizard doet

De [wizard](begrippen.md#wizard) is het commando `/setup`. Hij richt je project in. De wizard verandert de statussen in je tracker nooit zelf. Hij toont de stappen, en de beheerder van de tracker voert ze uit.

De namen van Linear zijn niet gecontroleerd. De documentatie van Linear was niet bereikbaar. De beheerder controleert ze bij het inrichten.

## Zonder tracker: de bestandsmodus

Werk je zonder tracker? Dan werk je in de [bestandsmodus](begrippen.md#bestandsmodus). Elk item is dan een bestand: het itembestand. De kolom staat in dat bestand in de regel `**Board:**`. In de tabellen heet dit "Bestanden".

## Woorden van de trackers

De tabellen gebruiken de woorden van elke tracker. Deze tabel legt ze uit.

| Tracker | Woord | Betekenis |
|---|---|---|
| Jira | categorie | Elke status hoort bij één van drie groepen: To Do, In Progress of Done |
| Jira | eigen status | Een status die Jira niet standaard heeft. De beheerder maakt hem aan. |
| Jira, Bestanden | resolutie | De reden waarom een item dicht is, bijvoorbeeld `Won't do` (niet doen) of Duplicate (dubbel) |
| Azure DevOps | procesmodel (Basic, Agile, Scrum process) | Het model van je Azure DevOps-project. Het model bepaalt welke statussen er zijn. |
| Azure DevOps | bordkolom | De kolom op het bord van Azure DevOps. Die kan anders heten dan de status. |
| Azure DevOps, GitHub | tag, label | Een woord op het item, bijvoorbeeld `spec:draft` of Blocked |
| GitHub | projectveld Status, Project Status | Het veld Status in een GitHub-project. De issue zelf is alleen open of dicht. |
| GitHub | closed as completed, not planned | Een issue gaat dicht als klaar (completed) of als niet gepland (not planned) |
| GitLab | Free, Premium, Ultimate | De abonnementen van GitLab. Een eigen status kan pas vanaf Premium. Met Free wordt het een label. |
| GitLab | label list | Een lijst op het bord die items met één label toont |
| Linear | type | Elke status hoort bij een type: backlog, unstarted, started, completed of canceled |
| Linear | cycle | Het woord van Linear voor een sprint |

Een [ouder-item](begrippen.md#ouder-item) is een feature of epic met kleinere items eronder. Een [sprint](begrippen.md#sprint) is een vaste periode in Scrum met AI.

Bron: de procesbestanden van de vijf werkprocessen.

## De kolommen die overal gelijk zijn

Backlog, [Refining](begrippen.md#refining) en [Ready](begrippen.md#ready) zijn in elk werkproces gelijk. Ze staan daarom niet in de tabellen per werkproces.

| Tracker | **Backlog** | **Refining** | **Ready** |
|---|---|---|---|
| Jira | Backlog (status categorie To Do) | Refining (eigen status, categorie To Do) | Ready (eigen status, categorie To Do) |
| Azure DevOps | New (Basic process: To Do), bordkolom Backlog | New (Basic: To Do) + tag spec:draft, bordkolom Refining | Scrum process: Approved. Agile en Basic process: New (To Do) + tag spec:ready. Bordkolom Ready. |
| GitHub | Projectveld Status: Backlog | Projectveld Status: Refining | Projectveld Status: Ready |
| GitLab | status Backlog (categorie To do) | status Refining (categorie To do) | status Ready (categorie To do) |
| Linear (niet gecontroleerd) | Backlog (type backlog) | Refining (type backlog) | Ready (type unstarted) |
| Bestanden | `**Board:** backlog` | `**Board:** refining` | `**Board:** ready` |

## Kanban

Wat elke kolom betekent, lees je in [Kanban](../werkprocessen/kanban.md).

<details>
<summary>Kanban in Jira</summary>

| Kolom | Status in Jira |
|---|---|
| **Next (belofte)** | Selected for Development |
| **In progress (ontwerp en bouw)** | In Progress |
| **In review** | In Review |
| **Ready to release** | Ready to release (eigen status, categorie In progress) |
| **Done** | Done |
| **Removed** | Cancelled (categorie Done, resolutie `Won't do`) |

</details>
<details>
<summary>Kanban in Azure DevOps</summary>

| Kolom | Status in Azure DevOps |
|---|---|
| **Next (belofte)** | Scrum process: Committed, Agile process: Active (kolom Next) |
| **In progress (ontwerp en bouw)** | Active (kolom In progress, gesplitst in Doing en Done). Doing is het werk dat bezig is. Done is hier het werk dat klaar is voor de volgende kolom. |
| **In review** | Resolved (kolom In review) |
| **Ready to release** | Resolved (kolom Ready to release) |
| **Done** | Closed |
| **Removed** | Removed |

</details>
<details>
<summary>Kanban in GitHub</summary>

| Kolom | Status in GitHub |
|---|---|
| **Next (belofte)** | Status: Next |
| **In progress (ontwerp en bouw)** | Status: In progress |
| **In review** | Status: In review |
| **Ready to release** | Status: Ready to release. De standaardregel van GitHub zet een item na de merge op Done. Hier zet die regel het item op Ready to release. |
| **Done** | Status: Done (issue gesloten als completed) |
| **Removed** | issue gesloten als not planned (Status: Removed) |

</details>
<details>
<summary>Kanban in GitLab</summary>

| Kolom | Status in GitLab |
|---|---|
| **Next (belofte)** | Next (categorie To do) |
| **In progress (ontwerp en bouw)** | In progress (categorie In progress) |
| **In review** | In review (categorie In progress) |
| **Ready to release** | Ready to release (categorie In progress) |
| **Done** | Done (categorie Done) |
| **Removed** | `Won't do` (categorie Canceled) |

</details>
<details>
<summary>Kanban in Linear (niet gecontroleerd)</summary>

| Kolom | Status in Linear |
|---|---|
| **Next (belofte)** | Next (type unstarted) |
| **In progress (ontwerp en bouw)** | In Progress (type started) |
| **In review** | In Review (type started) |
| **Ready to release** | Ready to release (type started) |
| **Done** | Done (type completed) |
| **Removed** | Canceled (type canceled) |

</details>
<details>
<summary>Kanban in Bestanden</summary>

| Kolom | Status in Bestanden |
|---|---|
| **Next (belofte)** | `**Board:** committed` |
| **In progress (ontwerp en bouw)** | `**Board:** in-progress` |
| **In review** | `**Board:** in-review` |
| **Ready to release** | `**Board:** ready-to-release` |
| **Done** | `**Board:** done` |
| **Removed** | `**Board:** removed` |

</details>

## Scrum met AI

Wat elke kolom betekent, lees je in [Scrum met AI](../werkprocessen/scrum-ai.md).

<details>
<summary>Scrum met AI in Jira</summary>

| Kolom | Status in Jira |
|---|---|
| **Sprint Backlog (nog niet gestart)** | To Do + veld Sprint = de lopende sprint |
| **In progress** | In Progress |
| **Blocked** | Blocked (categorie In Progress) |
| **In review** | In Review (categorie In Progress) |
| **Done** | Done (meest rechtse kolom) |
| **Released** | Released (categorie Done, zelfde meest rechtse kolom) |
| **Removed** | Canceled (categorie Done, meest rechtse kolom) |

</details>
<details>
<summary>Scrum met AI in Azure DevOps</summary>

| Kolom | Status in Azure DevOps |
|---|---|
| **Sprint Backlog (nog niet gestart)** | Committed + Iteration Path = de lopende sprint + bordkolom To do |
| **In progress** | Committed + bordkolom Doing |
| **Blocked** | Committed + tag Blocked + bordkolom Doing |
| **In review** | Committed + bordkolom In Review |
| **Done** | Done |
| **Released** | Done + tag released |
| **Removed** | Removed |

</details>
<details>
<summary>Scrum met AI in GitHub</summary>

| Kolom | Status in GitHub |
|---|---|
| **Sprint Backlog (nog niet gestart)** | issue status Todo + Iteration = @current (de iteratie die nu loopt) |
| **In progress** | issue status In progress |
| **Blocked** | Project Status Blocked (issue open) |
| **In review** | issue status In review |
| **Done** | issue status Done (gesloten als completed) |
| **Released** | gesloten als completed + Project Status Released |
| **Removed** | gesloten als Not planned (of Duplicate) |

</details>
<details>
<summary>Scrum met AI in GitLab</summary>

| Kolom | Status in GitLab |
|---|---|
| **Sprint Backlog (nog niet gestart)** | status To do + iteration = current |
| **In progress** | status In progress |
| **Blocked** | status Blocked (categorie In progress) |
| **In review** | status In review (categorie In progress) |
| **Done** | status Done (sluit het item) |
| **Released** | status Released (categorie Done) |
| **Removed** | status `Won't do` (of Duplicate) |

</details>
<details>
<summary>Scrum met AI in Linear (niet gecontroleerd)</summary>

| Kolom | Status in Linear |
|---|---|
| **Sprint Backlog (nog niet gestart)** | Todo (type unstarted) + cycle = current |
| **In progress** | In Progress (type started) |
| **Blocked** | Blocked (type started) |
| **In review** | In Review (type started) |
| **Done** | Done (type completed) |
| **Released** | Released (type completed) |
| **Removed** | Canceled (type canceled) of Duplicate |

</details>
<details>
<summary>Scrum met AI in Bestanden</summary>

| Kolom | Status in Bestanden |
|---|---|
| **Sprint Backlog (nog niet gestart)** | `**Board:** sprint` + **Sprint:** <id> |
| **In progress** | `**Board:** in-progress`. Werkt een agent aan het item, dan staat er ook **Agent:** claude. Elke stap voegt een regel toe onder "## History" (de geschiedenis van het item). |
| **Blocked** | `**Board:** blocked` |
| **In review** | `**Board:** review` |
| **Done** | `**Board:** done` |
| **Released** | `**Board:** released` |
| **Removed** | `**Board:** removed` |

</details>

## Scrumban

Wat elke kolom betekent, lees je in [Scrumban](../werkprocessen/scrumban.md).

<details>
<summary>Scrumban in Jira</summary>

| Kolom | Status in Jira |
|---|---|
| **Design** | Design (eigen status, categorie In Progress) |
| **Build** | In Progress |
| **Review** | In Review (eigen status, categorie In Progress) |
| **Release** | Ready to Release (eigen status, categorie In Progress) |
| **In delivery (ouder-item)** | In Progress (feature/epic) |
| **Done** | Done (meest rechtse kolom) |
| **Removed** | Done + resolutie `Won't Do` of Duplicate |

</details>
<details>
<summary>Scrumban in Azure DevOps</summary>

| Kolom | Status in Azure DevOps |
|---|---|
| **Design** | Active, kolom Design (In Progress) |
| **Build** | Active, kolom Build (In Progress) |
| **Review** | Active, kolom Review (In Progress) |
| **Release** | Resolved, kolom Release (Resolved) |
| **In delivery (ouder-item)** | Active (Feature/Epic) |
| **Done** | Closed (Completed) |
| **Removed** | Removed (Removed) |

</details>
<details>
<summary>Scrumban in GitHub</summary>

| Kolom | Status in GitHub |
|---|---|
| **Design** | Project Status 'Design' (issue status In progress) |
| **Build** | Project Status 'Build' (issue status In progress) |
| **Review** | Project Status 'In review' (issue status In review) |
| **Release** | Project Status 'Release' (de issue gaat pas dicht bij Done) |
| **In delivery (ouder-item)** | Project Status 'In delivery' (ouder-issue met sub-issues) |
| **Done** | Project Status 'Done', issue gesloten als completed |
| **Removed** | issue gesloten als Not planned of Duplicate |

</details>
<details>
<summary>Scrumban in GitLab</summary>

| Kolom | Status in GitLab |
|---|---|
| **Design** | label list 'flow-design' |
| **Build** | label list 'flow-build' (status In progress) |
| **Review** | label list 'flow-review' |
| **Release** | label list 'flow-release' |
| **In delivery (ouder-item)** | epic of ouder-work item staat open |
| **Done** | Closed (status Done) |
| **Removed** | Closed (status `Won't do` of Duplicate) |

</details>
<details>
<summary>Scrumban in Linear (niet gecontroleerd)</summary>

| Kolom | Status in Linear |
|---|---|
| **Design** | Design (eigen status, type started) |
| **Build** | In Progress (type started) |
| **Review** | In Review (type started) |
| **Release** | Releasing (eigen status, type started) |
| **In delivery (ouder-item)** | project of ouder-issue In Progress |
| **Done** | Done (type completed) |
| **Removed** | Canceled (type canceled, of Duplicate) |

</details>
<details>
<summary>Scrumban in Bestanden</summary>

| Kolom | Status in Bestanden |
|---|---|
| **Design** | `**Board:** design` |
| **Build** | `**Board:** build` |
| **Review** | `**Board:** review` |
| **Release** | `**Board:** release` |
| **In delivery (ouder-item)** | `**Board:** in-delivery` |
| **Done** | `**Board:** done` |
| **Removed** | `**Board:** removed` met een resolutie: `won't do` (niet doen), `duplicate` (dubbel), `split` (gesplitst) of `rolled back` (teruggedraaid) |

</details>

## Standaard Agile

Wat elke kolom betekent, lees je in [Standaard Agile](../werkprocessen/agile.md).

<details>
<summary>Standaard Agile in Jira</summary>

| Kolom | Status in Jira |
|---|---|
| **In progress** | In Progress (+ vlag voor geblokkeerd) |
| **In review** | In Review (eigen status, categorie In Progress) |
| **Merged** | Merged (eigen status, categorie In Progress) |
| **Done** | Done (categorie Done, meest rechtse kolom) |
| **Removed** | `Won't Do` (categorie Done, resolutie `Won't do`) |

</details>
<details>
<summary>Standaard Agile in Azure DevOps</summary>

| Kolom | Status in Azure DevOps |
|---|---|
| **In progress** | Active (+ tag Blocked) |
| **In review** | Resolved + bordkolom In review |
| **Merged** | Resolved + bordkolom Merged |
| **Done** | Closed |
| **Removed** | Removed |

</details>
<details>
<summary>Standaard Agile in GitHub</summary>

| Kolom | Status in GitHub |
|---|---|
| **In progress** | open + Project Status In progress (+ label blocked) |
| **In review** | open + Project Status In review |
| **Merged** | open + Project Status Merged. De pull request verwijst met Refs naar de issue: het woord `Refs <key>` legt een link, maar sluit de issue niet. De workflow 'Pull request merged' staat uit. |
| **Done** | gesloten als completed + Project Status Done |
| **Removed** | gesloten als not planned |

</details>
<details>
<summary>Standaard Agile in GitLab</summary>

| Kolom | Status in GitLab |
|---|---|
| **In progress** | status In progress (+ label blocked) |
| **In review** | status In review (categorie In progress) |
| **Merged** | status Merged (categorie In progress) |
| **Done** | status Done (closes the item) |
| **Removed** | status `Won't do` (categorie Canceled) |

</details>
<details>
<summary>Standaard Agile in Linear (niet gecontroleerd)</summary>

| Kolom | Status in Linear |
|---|---|
| **In progress** | In Progress (type started) (+ label blocked) |
| **In review** | In Review (type started) |
| **Merged** | Merged (type started). De automatisering voor een gemergde pull request zet de issue op deze status. |
| **Done** | Done (type completed) |
| **Removed** | Canceled (type canceled) |

</details>
<details>
<summary>Standaard Agile in Bestanden</summary>

| Kolom | Status in Bestanden |
|---|---|
| **In progress** | `**Board:** in-progress` (+ **Assignee:** <persoon>, en de markering **Agent:**) |
| **In review** | `**Board:** in-review` |
| **Merged** | `**Board:** merged` |
| **Done** | `**Board:** done` |
| **Removed** | `**Board:** removed` |

</details>

## Autonoom

Wat elke kolom betekent, lees je in [Autonoom](../werkprocessen/autonoom.md).

<details>
<summary>Autonoom in Jira</summary>

| Kolom | Status in Jira |
|---|---|
| **Building** | In Progress |
| **Verifying** | In Review |
| **Awaiting Go** | Awaiting Go (eigen status, categorie In Progress) |
| **Releasing** | Releasing (eigen status, categorie In Progress) |
| **Tracking (ouder-item)** | In Progress |
| **Done** | Done (resolutie Done) |
| **Removed** | Cancelled (resolutie `Won't do`, Duplicate, of Rolled back) |

</details>
<details>
<summary>Autonoom in Azure DevOps</summary>

| Kolom | Status in Azure DevOps |
|---|---|
| **Building** | Active |
| **Verifying** | Resolved |
| **Awaiting Go** | Awaiting Go (eigen status, categorie Resolved) |
| **Releasing** | Releasing (eigen status, categorie Resolved) |
| **Tracking (ouder-item)** | Active |
| **Done** | Closed |
| **Removed** | Removed als het type work item die status heeft. Anders Closed met de reden Removed. De wizard leest de statussen van elk type. |

</details>
<details>
<summary>Autonoom in GitHub</summary>

| Kolom | Status in GitHub |
|---|---|
| **Building** | In progress |
| **Verifying** | In review |
| **Awaiting Go** | Awaiting Go (een optie van het projectveld Status, dus een GitHub-project is nodig) |
| **Releasing** | Releasing (een optie van het projectveld Status, dus een GitHub-project is nodig) |
| **Tracking (ouder-item)** | In progress |
| **Done** | Done (issue gesloten als completed) |
| **Removed** | Not planned (issue gesloten als not planned) |

</details>
<details>
<summary>Autonoom in GitLab</summary>

| Kolom | Status in GitLab |
|---|---|
| **Building** | In progress |
| **Verifying** | In review (eigen status met Premium of Ultimate, een label met Free) |
| **Awaiting Go** | Awaiting Go (eigen status met Premium of Ultimate, een label met Free) |
| **Releasing** | Releasing (eigen status met Premium of Ultimate, een label met Free) |
| **Tracking (ouder-item)** | In progress |
| **Done** | Done |
| **Removed** | `Won't do` |

</details>
<details>
<summary>Autonoom in Linear (niet gecontroleerd)</summary>

| Kolom | Status in Linear |
|---|---|
| **Building** | In Progress (type started) |
| **Verifying** | In Review (type started) |
| **Awaiting Go** | Awaiting Go (type started) |
| **Releasing** | Releasing (type started) |
| **Tracking (ouder-item)** | In Progress (type started) |
| **Done** | Done (type completed) |
| **Removed** | Canceled (type canceled) |

</details>
<details>
<summary>Autonoom in Bestanden</summary>

| Kolom | Status in Bestanden |
|---|---|
| **Building** | `**Board:** Building` |
| **Verifying** | `**Board:** Verifying` |
| **Awaiting Go** | `**Board:** Awaiting Go` |
| **Releasing** | `**Board:** Releasing` |
| **Tracking (ouder-item)** | `**Board:** Tracking` |
| **Done** | `**Board:** Done` |
| **Removed** | `**Board:** Removed` |

</details>

## Lees verder

- [Het backlog-deel](../02-de-backlog.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
