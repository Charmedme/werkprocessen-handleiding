---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Business Analyst
---

# Business Analyst: wat je doet en wat je beslist

> **In het kort**
>
> * Je bereidt het [item](../naslag/begrippen.md#item) voor. De [Product Owner](../naslag/begrippen.md#product-owner) keurt het goed.
> * De agent doet bijna al het schrijfwerk als business analist.
> * Je hebt geen eigen [beslismoment](../naslag/begrippen.md#beslismoment): je doet het werk en je controleert het.

Hier lees je wat je als Business Analyst doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je maakt van een behoefte regels en voorbeelden die een team kan bouwen en testen.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Bereidt items voor in het [backlog-deel](../naslag/begrippen.md#backlog-deel). Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je leest de huidige regels en het gedrag van het systeem.
- Je schrijft regels en voorbeelden. Je zoekt een voorbeeld net onder, precies op en net boven elke grens. Bij een leeftijdsgrens van 18 zijn dat 17, 18 en 19.
- Je schrijft de [Behaviour spec](../naslag/begrippen.md#behaviour-spec) en de vragen aan de Product Owner.
- Werk je met een Product Owner en een Business Analyst? Dan controleer je het concept van de agent, voordat het naar de Product Owner gaat.

## Wat je doet bij de overdracht

- Je maakt het bericht voor de Product Owner klaar en controleert de checklist.
- Je keurt niet zelf goed: jij maakte het item.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design en Build | Na een [weg terug](../naslag/begrippen.md#weg-terug) pas je het item aan in een nieuwe verfijnronde. | De agent past de tekst aan en toont de gewijzigde regels. |
| Verify, Release en Learn | Geen vaste taak. | - |

## Wat je beslist

- niets alleen: je bereidt besluiten voor de Product Owner voor

Je woorden: geen. Als deze rol typ je geen eigen beslissingswoord. Een beslissingswoord is het korte woord waarmee een persoon een besluit vastlegt, zoals `ready` of `go`. Je maakt het bericht voor de Product Owner klaar. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| De agent heeft een concept (Product Owner met Business Analyst) | Controleer het concept voordat het naar de Product Owner gaat | Het item, met het [label](../naslag/begrippen.md#label) `spec:draft` | Geen (blijft in [Refining](../naslag/begrippen.md#refining)) |
| Er zijn open productvragen | Laat de agent alle vragen in één bericht zetten | Eén reactie op het item | Geen (blijft in Refining) |
| Een [developer](../naslag/begrippen.md#developer) stuurt het item terug | Doe een nieuwe verfijnronde | Het item, met de gewijzigde regels | Refining |

## Wat de agent voor je doet

In het backlog-deel doet de agent dit voor je. Wat de agent na de [overdracht](../naslag/begrippen.md#overdracht) doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

- leest de code en de documentatie
- schrijft de criteria, de regels en de Behaviour spec
- laat een [verse agent](../naslag/begrippen.md#verse-agent) het item nakijken
- bundelt de open vragen in één bericht

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/product-flow:refine` | Een item klaar maken |
| `/product-flow:user-story` | Een [story](../naslag/begrippen.md#story) schrijven |
| `/product-flow:bug-item` | Een [bug-item](../naslag/begrippen.md#bug) schrijven |
| `/product-flow:example-mapping` | Voorbeelden per regel verzamelen |
| `/product-flow:to-backlog` | Een idee omzetten in items |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

Alleen of in een klein team is de Business Analyst een rol van de Product Owner. In een team van 4 tot 9 mensen combineert de Product Owner of een developer deze rol. Geen werkproces geeft de Business Analyst een eigen naam in het [procesbestand](../naslag/begrippen.md#procesbestand).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

In de [wizard](../naslag/begrippen.md#wizard) kies je de manier van werken: `one` (één persoon) of `po-ba` (Product Owner en Business Analyst).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
