---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Product Owner
---

# Product Owner: wat je doet en wat je beslist

> **In het kort**
>
> * Je bent de enige die zegt dat een [item](../naslag/begrippen.md#item) klaar is om te bouwen.
> * De agent schrijft en verfijnt de items. Jij beantwoordt de vragen en beslist.
> * Je hebt per klein item twee [beslismomenten](../naslag/begrippen.md#beslismoment), en één extra bij een open vraag.

Hier lees je wat je als Product Owner doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je beslist wat het team bouwt en in welke volgorde. Zo haal je de meeste waarde uit het werk van het team.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Verplicht | Zegt `ready` (het item is klaar om te bouwen), bepaalt de volgorde en zet items in [Next](../naslag/begrippen.md#next). Kanban noemt deze rol Service Request Manager. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Verplicht | Zegt ready, bepaalt de volgorde en beoordeelt het resultaat van de [sprint](../naslag/begrippen.md#sprint). |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Verplicht | Zegt ready, bepaalt de volgorde van Ready en kiest bij het [bestelpunt](../naslag/begrippen.md#bestelpunt) nieuwe items om te [verfijnen](../naslag/begrippen.md#verfijnen). |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Verplicht | Zegt ready en bepaalt de volgorde in de iteratieplanning. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Verplicht | Doet de [intake](../naslag/begrippen.md#intake): doel, grenzen, ready en goedkeuring van de intake-pull request. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je bevestigt het doel en de [route](../naslag/begrippen.md#route) van een verzoek. Je antwoordt op de vragen, of je typt `ok` voor de aanbevolen antwoorden.
- Je beantwoordt alle open productvragen in één bericht.
- Je zet de items in **[Backlog](../naslag/begrippen.md#backlog)** en **Ready** in volgorde.

## Wat je doet bij de overdracht

- Je bent de enige die goedkeurt. Je typt `ready <key>`, of `change`, `split`, `park` of `remove`.
- Je kunt het werk overlaten aan een Business Analyst. Het woord "ready" blijft bij jou of bij je vaste vervanger.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design en Build | Je beantwoordt de productvragen van de [developers](../naslag/begrippen.md#developer). | De agent stelt de vraag in één reactie, met een aanbevolen antwoord. |
| Release | Je hoort wat er live gaat. In een klein team geef je soms zelf de Go: het besluit dat de wijziging live mag. Go is hier geen programmeertaal. | De agent maakt het [releaseverslag](../naslag/begrippen.md#releaseverslag). |
| Learn | Je leest de meting na de release. Je kiest welke bevinding een nieuw item wordt. | De agent verzamelt de meting en stelt items voor. |
| Elke fase | Alleen jij stopt een item. Je doet mee aan de review en de [retro](../naslag/begrippen.md#retrospective). | De agent zet je besluit door op het [bord](../naslag/begrippen.md#bord). |

## Wat je beslist

- het doel en de route van een verzoek
- elk antwoord op een productvraag
- ready, splitsen, parkeren en weghalen
- de volgorde van het werk

Je woorden, de beslissingswoorden die jij typt: `ok`, `skip`, `ready <key>`, `change <tekst>`, `split <key>`, `park <key>`, `remove <key> <reden>`, `commit <keys>`, `accept <key>`, `verdict <key>`. Met `skip` sla je de vragenronde over, en met `accept <key>` aanvaard je een resultaat. Met `verdict <key>` laat je een spike doorgaan, vraag je meer uitleg of stop je hem. Let op: `commit <keys>` is geen git-commit. Met dat woord zet je items in Next, de sprint of de [iteratie](../naslag/begrippen.md#iteratie). In Scrumban kies je er items mee om te verfijnen.

Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het bord staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Er komt een nieuw verzoek | Beantwoord de vragen over het doel, of typ `ok` | Het [flowbestand](../naslag/begrippen.md#flowbestand) `docs/flow/<slug>.md` | [Refining](../naslag/begrippen.md#refining) |
| De agent stelt een productvraag | Beantwoord alle vragen in één bericht | De [sessie](../naslag/begrippen.md#sessie), of een reactie op het item | Geen (blijft in Refining) |
| De agent vraagt "Is dit item klaar om te bouwen?" | Typ `ready <key>`, of `change <tekst>` | Een reactie "Ready for development" op het item | Ready |
| Een item is niet nodig | Typ `remove <key> <reden>` | Een reactie met je besluit op het item | [Removed](../naslag/begrippen.md#removed) |
| Je wilt een andere volgorde | Zet Backlog en Ready in volgorde | Het volgordeveld van de [tracker](../naslag/begrippen.md#tracker), of `docs/backlog/order.md` | Geen |
| De sprint eindigt (Scrum met AI) | Zeg in de [Sprint Review](../naslag/begrippen.md#sprint-review) of het sprintdoel gehaald is | Het sprintverslag `docs/sprints/<sprint-id>.md`, via een [pull request](../naslag/begrippen.md#pull-request) | Geen |
| Na de release | Lees de meting en kies de bevindingen | De regel "## Learn" in het flowbestand | Backlog (een nieuw item per bevinding) |

Een andere volgorde verandert niets aan een gestart item. Stoppen kan alleen met `park` of `remove`. Met `accept <key>` neem je een bevinding na de release aan.

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- schrijft het concept van elk item
- verfijnt het item met een [verse agent](../naslag/begrippen.md#verse-agent)
- zoekt dubbele items
- zet het item in de tracker na jouw ja

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/flow` | Een verzoek starten of een item verder brengen (gepland) |
| `/product-flow:to-backlog` | Een idee omzetten in items |
| `/product-flow:user-story` | Een [story](../naslag/begrippen.md#story) schrijven of splitsen |
| `/product-flow:bug-item` | Een [bug-item](../naslag/begrippen.md#bug) schrijven |
| `/product-flow:feature en /product-flow:epic` | Een [feature](../naslag/begrippen.md#feature) of [epic](../naslag/begrippen.md#epic) schrijven |
| `/product-flow:refine` | Een item klaar maken |
| `/product-flow:backlog-push` | Items in de tracker zetten |
| `/product-flow:product-goal` | Een product- of sprintdoel schrijven |
| `/product-flow:prototype` | Een snel prototype voor één productvraag |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

Alleen: je hebt alle rollen. In een team van 2 tot 3 mensen ben je ook Business Analyst en Product Manager, en vaak [Release Manager](../naslag/begrippen.md#release-manager). In een team van 4 tot 9 mensen is Product Owner een aparte rol.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Kanban noemt je de Service Request Manager. Het autonome proces noemt je de [aanvrager](../naslag/begrippen.md#aanvrager). In het procesbestand heet de rol in elk proces `po`. De Product Manager is in deze [plugins](../naslag/begrippen.md#plugin) een rol van de Product Owner. Bij een epic of [spike](../naslag/begrippen.md#spike) kies je dan tussen go (doorgaan), clarify (eerst meer uitleg) en kill (stoppen).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
