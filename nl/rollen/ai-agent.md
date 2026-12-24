---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: AI-agent
---

# AI-agent: wat de agent doet en wat een mens beslist

> **In het kort**
>
> * De agent bereidt voor, voert uit en controleert. De agent neemt nooit een besluit.
> * De agent verplaatst een [item](../naslag/begrippen.md#item) alleen na het besluit van een persoon, en een check controleert dat.
> * De agent voegt nooit samen, keurt nooit goed en zet nooit iets in productie.

Op deze pagina lees je wat de agent doet in elk deel van het werk, en waar een mens beslist. Zo weet je wat je van de agent kunt verwachten, en wat altijd bij jou blijft.

## Wat het doel van de agent is

De agent doet het werk dat geen besluit is. Zo houdt het team weinig [beslismomenten](../naslag/begrippen.md#beslismoment) over, en elk moment is nuttig. Een agent is een [sessie](../naslag/begrippen.md#sessie) van [Claude Code](../naslag/begrippen.md#claude-code), of een [sub-agent](../naslag/begrippen.md#sub-agent) die de sessie start.

## In welke werkprocessen de agent meewerkt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Verplicht | Bouwt als [bezorg-agent](../naslag/begrippen.md#bezorg-agent) en controleert als [review-agent](../naslag/begrippen.md#review-agent). Neemt nooit een besluit. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat de agent doet in het backlog-deel

- noteert het verzoek en zoekt dubbele items
- stelt vragen over het doel, met een aanbevolen antwoord
- zoekt de feiten in de code, de documentatie en de besluiten
- schrijft het item met criteria en een [Behaviour spec](../naslag/begrippen.md#behaviour-spec)
- laat een [verse agent](../naslag/begrippen.md#verse-agent) het item nakijken vanuit business, testen en ontwikkeling

## Wat de agent doet bij de overdracht

- draait de [ready-check](../naslag/begrippen.md#ready-check) en toont de uitslag
- vraagt in een eigen bericht: "Is dit item klaar om te bouwen?"
- schrijft na het ja de [overdracht](../naslag/begrippen.md#overdracht) op het item

## Wat de agent doet na de overdracht

| Fase | Wat de agent doet | Waar een persoon beslist |
|---|---|---|
| Design | Stelt technische vragen, maakt het plan, en bij schermwerk het UX-ontwerp | [developer](../naslag/begrippen.md#developer) keurt het plan goed. UX Designer en Tech Lead keuren hun ontwerp goed. |
| Build | Schrijft eerst een test, dan de code, één regel tegelijk | developer keurt de vergrendeling van een test met hoog risico goed |
| Verify | Draait alle tests en laat een verse agent de code en de beveiliging nakijken | developer typt `pr <key>`. Een andere developer keurt de [pull request](../naslag/begrippen.md#pull-request) goed. |
| Release | Maakt het [releaseverslag](../naslag/begrippen.md#releaseverslag) en de releasenotities | [Release Manager](../naslag/begrippen.md#release-manager) geeft de Go: het besluit dat de wijziging live mag |
| Learn | Verzamelt de meting en stelt nieuwe items voor | [Product Owner](../naslag/begrippen.md#product-owner) kiest welke bevinding een item wordt |

De agent verplaatst een item pas na jouw woord. De tabel toont wat er na elk woord gebeurt.

## Wat de agent doet na jouw woord

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Jij typt | Wat de agent doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| `ok` bij het doel | Zoekt de feiten en schrijft het item | Het [flowbestand](../naslag/begrippen.md#flowbestand) `docs/flow/<slug>.md` | [Refining](../naslag/begrippen.md#refining) |
| `ready <key>` | Zet het [label](../naslag/begrippen.md#label) en schrijft de overdracht | Een reactie "Ready for development" op het item | Ready |
| `ok` bij het plan | Bouwt test-first | Het werkverslag `run.md` in `docs/work/` | Geen (blijft in de bouwkolom) |
| `pr <key>` | Pusht de [branch](../naslag/begrippen.md#branch) en opent de pull request | De pull request | In review |
| `go <key>` | Niets: de [pipeline](../naslag/begrippen.md#pipeline) zet het live | Het releaseverslag `docs/releases/<versie-of-datum>.md` | [Done](../naslag/begrippen.md#done), na een groene controle |

## Wat de agent nooit doet

Sommige stappen blijven altijd bij een mens. De agent doet nooit dit:

- een pull request samenvoegen
- een pull request of een item goedkeuren
- iets in productie zetten of terugdraaien
- "Approved:" of "Go:" schrijven uit eigen woorden
- een productvraag zelf beantwoorden

## Hoe een besluit vastligt

Hoe weet een check dat jij besliste? Dat gaat zo:

1. Jij typt een woord, bijvoorbeeld `ready SHOP-12`.
2. Een [hook](../naslag/begrippen.md#hook) schrijft dat woord in `.work-process/decisions.jsonl`. Dat is een [zachte check](../naslag/begrippen.md#zachte-check).
3. Een check bij het verplaatsen zoekt jouw besluit. Zonder besluit weigert de check de stap.
4. Een sterker bewijs is een besluit op de server. Voorbeelden: een goedkeuring in de pull request, of van een omgeving.

<details>
<summary>Welke agents er zijn</summary>

| Agent | Taak |
|---|---|
| De hoofdsessie | Leidt het werk aan één item en praat met jou |
| Een verse [reviewer](../naslag/begrippen.md#reviewer) | Kijkt het item of de code na zonder het eerdere werk te kennen |
| senior, medior en medior-large | Dit zijn namen van agents, geen niveaus van mensen. Samen bouwen ze een groot item als agentteam: de senior ontwerpt en bouwt de kern, de mediors bouwen de werkpakketten. Medior-large krijgt de moeilijke pakketten. |
| security-reviewer | Doet één [securityreview](../naslag/begrippen.md#securityreview) van de hele wijziging |
| ux-designer | Maakt het UX-ontwerp en de review van de schermen |
| Bezorg-agent en review-agent | Bouwen en controleren in het autonome proces, onder een eigen botaccount |

</details>

## Als je alleen werkt

Alleen werken kan: de agent geeft dan de tweede blik. Een verse agent kijkt het item na, schrijft de [verborgen tests](../naslag/begrippen.md#verborgen-tests) en draait de review in [CI](../naslag/begrippen.md#ci). Dat is een zwakkere check dan een tweede persoon. Daarom blijft de Go van jou de check van een mens.

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [De weg van een verzoek naar productie](../01-hoe-het-werkt.md)
- [Harde checks per werkproces](../naslag/harde-checks.md)
