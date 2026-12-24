---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: DevOps Engineer
---

# DevOps Engineer: wat je doet en wat je beslist

> **In het kort**
>
> * Jij maakt de checks hard: [branchbeveiliging](../naslag/begrippen.md#branchbeveiliging), verplichte checks en goedkeuring per omgeving.
> * De agent schrijft pipelinebestanden als wijziging in een [pull request](../naslag/begrippen.md#pull-request).
> * De agent zet nooit iets in productie.

Hier lees je wat je als DevOps Engineer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je bouwt en onderhoudt de weg van een [commit](../naslag/begrippen.md#commit) naar productie: [CI](../naslag/begrippen.md#ci), omgevingen en de [pipeline](../naslag/begrippen.md#pipeline).

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Zet bij het inrichten één keer de [serverinstellingen](../naslag/begrippen.md#serverinstelling) aan. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Zet bij het inrichten één keer de serverinstellingen aan. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Zet bij het inrichten één keer de serverinstellingen aan. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Zet bij het inrichten één keer de serverinstellingen aan. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Verplicht | Bouwt en onderhoudt de pipeline en de serverinstellingen. Zonder die checks weigert de [wizard](../naslag/begrippen.md#wizard) dit werkproces. |

Nu volg je een [item](../naslag/begrippen.md#item) door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Geen taak per item. Upgrades en pipelinewerk komen binnen als [klus](../naslag/begrippen.md#klus) (chore).

## Wat je doet bij de overdracht

- Je zorgt dat de server de bewijzen eist: branchbeveiliging, verplichte checks en goedkeuring van een omgeving. De wizard leest ze terug.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Build | Je zorgt dat dezelfde commando's lokaal en in CI werken. | De agent past pipelinebestanden aan in een pull request. |
| Verify | Je regelt de pull request, het wachten op CI en het lezen van een mislukte [run](../naslag/begrippen.md#run). | De agent schrijft een notitie bij een mislukte run. |
| Release | De pipeline bouwt één keer. Daarna zet de pipeline die build uit in elke omgeving. Een aparte job kan de release terugdraaien. | De agent zet nooit iets in productie. |

## Wat je beslist

- de beheertaken op de git-server
- de inloggegevens voor productie

Je woorden, de beslissingswoorden die jij typt: `apply <n>` en `verify` in de wizard. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| De pipeline moet anders | Laat de agent een [klus-item](../naslag/begrippen.md#klus) en een pull request maken | De pull request met de pipelinebestanden | [Backlog](../naslag/begrippen.md#backlog) |
| De wizard toont een serverinstelling | Voer de instelling uit met `apply <n>` | De git-server | Geen |
| Een run in CI faalt | Lees de notitie van de agent | Een notitie bij de mislukte run | Geen |

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- toont de serverinstellingen, en hoe je elke instelling terugdraait

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/setup` | Checks en [vangrails](../naslag/begrippen.md#vangrails) inrichten |
| `/dev-stack:aspire` | Een AppHost van Aspire: het .NET-project dat de onderdelen van een .NET-app samen start. Alleen voor .NET-projecten. |
| `/dev-stack:dotnet-observability` | Logs, traces en metingen |
| `work-process:process-setup` | Het werkproces inrichten (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen is dit een rol van een [developer](../naslag/begrippen.md#developer), samen met Tech Lead. In een team van 4 tot 9 mensen combineren 1 of 2 developers DevOps en [SRE](../naslag/begrippen.md#sre).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Geen werkproces geeft deze rol een eigen naam in het procesbestand. Het procesbestand noemt wel twee accounts voor automatisering die jij beheert. Zo'n account hoort bij een programma, niet bij een persoon: `automation` (Scrum met AI, Scrumban) en `ci` (autonoom).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
