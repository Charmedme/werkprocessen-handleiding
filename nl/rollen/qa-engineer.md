---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: QA Engineer
---

# QA Engineer: wat je doet en wat je beslist

> **In het kort**
>
> * Je kijkt naar het proces: hoe het team elk [item](../naslag/begrippen.md#item) maakt en controleert.
> * Je bent eigenaar van de checks, niet van een besluit over één item.
> * Je geeft bij een release één advies: go of no-go. Dat betekent: mag de release naar productie of niet. De [Release Manager](../naslag/begrippen.md#release-manager) beslist.

Hier lees je wat je als QA Engineer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je verbetert het proces zodat fouten niet ontstaan: de [kwaliteitspoorten](../naslag/begrippen.md#kwaliteitspoort), de [Definition of Done](../naslag/begrippen.md#definition-of-done) en de metingen.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Verbetert de checks en de kwaliteitspoorten, via een [pull request](../naslag/begrippen.md#pull-request). |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Verbetert de checks en de kwaliteitspoorten, via een pull request. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Verbetert de checks en de kwaliteitspoorten, via een pull request. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Verbetert de checks en de kwaliteitspoorten, via een pull request. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. De [proceseigenaar](../naslag/begrippen.md#proceseigenaar) bewaakt de checks. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je bent eigenaar van de checklist van de [overdracht](../naslag/begrippen.md#overdracht). Jij bepaalt welke punten erop staan en welk script ze controleert.
- Je stelt een wijziging voor in de [retrospective](../naslag/begrippen.md#retrospective). Je beoordeelt geen los item.

## Wat je doet bij de overdracht

- Je zorgt dat het script `readycheck.py` precies de punten van de checklist controleert. Geen besluit bij de overdracht.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je maakt de teststrategie van een [epic](../naslag/begrippen.md#epic): niveaus, omgevingen en data. | De agent schrijft het concept. |
| Verify | Je zorgt dat elke kwaliteitspoort een [CI-job](../naslag/begrippen.md#ci-job) is die kan falen. | De agent bouwt de scripts van de poorten. |
| Release | Je maakt het kwaliteitsverslag en geeft advies go of no-go. | De agent maakt het verslag. |
| Learn | Je brengt doorgeglipte fouten, wisselende tests (tests die soms slagen en soms falen) en reviewdata naar de retro. | De agent verzamelt de data en de metingen. |

## Wat je beslist

- een wijziging van een kwaliteitspoort, via een pull request

Je woorden: geen. Als deze rol typ je geen eigen beslissingswoord. Een beslissingswoord is het korte woord waarmee een persoon een besluit vastlegt, zoals `ready` of `go`. Een wijziging van een poort gaat via een pull request. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Een epic krijgt een ontwerp | Schrijf de teststrategie: niveaus, omgevingen en data | Het technische ontwerp van de epic (tech-design, gepland) | Geen |
| Een release komt eraan | Laat de agent het kwaliteitsverslag maken en geef je advies | Het [releaseverslag](../naslag/begrippen.md#releaseverslag) `docs/releases/<versie-of-datum>.md` | Geen. De Release Manager beslist. |
| Een poort moet anders | Stel de wijziging voor | Een pull request, met goedkeuring van een [code-eigenaar](../naslag/begrippen.md#code-eigenaar) | Geen |
| Tests geven wisselende uitslagen (flaky) | Breng ze naar de retro | Het kwaliteitsverslag | Geen |

Het kwaliteitsverslag noemt de open fouten per ernst, de risicodekking, de wisselende tests en een regel go of no-go. De risicodekking zegt welke risico's van de release de tests afdekken. De Release Manager beslist.

## Wat de agent voor je doet

Wat de agent voor je doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/dev-stack:dotnet-analyzers` | Codekwaliteit en analyzers |
| `/setup` | Checks aanzetten |
| `work-process:cycle` | Review en retro (gepland) |
| `quality-check` | Het kwaliteitsverslag (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen doen de [developers](../naslag/begrippen.md#developer) dit om de beurt, in de retrospective. In een team van 4 tot 9 mensen combineert de Tech Lead deze rol. Kwaliteit is van iedereen in het team.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Geen werkproces geeft deze rol een eigen naam in het procesbestand. Het is een rol van de Tech Lead of de [Flow lead](../naslag/begrippen.md#flow-lead).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
