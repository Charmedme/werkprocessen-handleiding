---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: SRE / Operations
---

# SRE / Operations: wat je doet en wat je beslist

> **In het kort**
>
> * Bij een [incident](../naslag/begrippen.md#incident) beslis jij, niet de [Product Owner](../naslag/begrippen.md#product-owner): `expedite <key>`.
> * Er loopt maximaal één [hotfix](../naslag/begrippen.md#hotfix) tegelijk.
> * De agent onderzoekt alleen lezend. Een persoon of de [pipeline](../naslag/begrippen.md#pipeline) draait terug.

Hier lees je wat je als SRE / Operations doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je houdt de dienst betrouwbaar in productie en leidt de aanpak als er een incident is.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Beslist als [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) over een hotfix, alleen bij een incident. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Voegt kennis van productie toe. Bij een incident beslist de [Release Manager](../naslag/begrippen.md#release-manager). |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Beslist als incident-eigenaar over een hotfix, alleen bij een hotfix. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Beslist als incident-eigenaar over een hotfix. Standaard neemt de Release Manager die rol erbij. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet als aparte rol. De Release Manager is de incident-eigenaar. |

Nu volg je een [item](../naslag/begrippen.md#item) door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je brengt incidenten en betrouwbaarheidswerk binnen.
- Voor een hotfix beslis je als incident-eigenaar.

## Wat je doet bij de overdracht

- Je bent eigenaar van de ene uitzondering: een hotfix gaat niet door [Refining](../naslag/begrippen.md#refining) en Ready.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Release | Na een rode controle draai je samen met de Release Manager terug. | De agent onderzoekt alleen lezend. |
| Learn | Je maakt de [postmortem](../naslag/begrippen.md#postmortem), met acties als items. Je bewaakt de serviceniveaus en de alerts. Een serviceniveau is een afspraak over hoe goed de dienst werkt, bijvoorbeeld de beschikbaarheid. Een alert is een automatische melding als de dienst onder die afspraak zakt. | De agent maakt de tijdlijn en het concept van de postmortem. |

## Wat je beslist

- [expedite](../naslag/begrippen.md#expedite): de hotfix gaat voor ander werk
- terugdraaien

Je woorden, de beslissingswoorden die jij typt: `expedite <key>`, `expedite <key> over <eerste key>`, `rollback <key>`, `route fix`. Met `route fix` zeg je dat de melding geen incident is. Het item gaat dan als gewone fix verder. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Productie is nu geraakt | Typ `expedite <key>` | Een reactie met je besluit op het item | De eerste bouwkolom van het werkproces |
| De [controle na de release](../naslag/begrippen.md#controle-na-de-release) is rood | Draai terug met de Release Manager | Het [releaseverslag](../naslag/begrippen.md#releaseverslag) | Geen |
| Een incident is voorbij | Maak de postmortem (Scrumban: binnen 5 werkdagen) | De regel "## Learn" van het [flowbestand](../naslag/begrippen.md#flowbestand) | [Backlog](../naslag/begrippen.md#backlog) (een nieuw item per actie) |

## Wat de agent voor je doet

Wat de agent voor je doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/product-flow:bug-item` | Het hotfix-formulier |
| `/dev-stack:dotnet-observability` | Logs, traces en metingen |
| `/dev-docs:doc-howto` | Runbooks schrijven: vaste stappen voor een taak of een storing |
| `operate` | Werk in productie (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen is dit een rol van een [developer](../naslag/begrippen.md#developer). In een team van 4 tot 9 mensen combineren 1 of 2 developers SRE en DevOps.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Kanban, Scrumban en Agile noemen je incident-eigenaar. In Scrum met AI heeft de Release Manager deze rol. In het autonome proces is de Release Manager de incident-eigenaar. Daar begint de agent direct aan een hotfix. Lees [Hotfix in het autonome proces](../howto/hotfix.md#hotfix-in-het-autonome-proces).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
