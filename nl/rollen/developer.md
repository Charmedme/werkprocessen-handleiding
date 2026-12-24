---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Developer
---

# Developer: wat je doet en wat je beslist

> **In het kort**
>
> * Je pakt een klaar [item](../naslag/begrippen.md#item) op, keurt het plan goed en opent de [pull request](../naslag/begrippen.md#pull-request).
> * De agent bouwt test-first, één regel tegelijk. Jij beslist.
> * Als [reviewer](../naslag/begrippen.md#reviewer) keur je de pull request van een andere developer goed, nooit die van jezelf.

Hier lees je wat je als Developer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je bouwt de wijziging met de tests. Je bent de persoon die verantwoordelijk is voor een item dat je oppakt.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Verplicht | Start een item, keurt het plan goed en opent de pull request. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Verplicht | Kiest items in de [Sprint Planning](../naslag/begrippen.md#sprint-planning), start een item, keurt het plan goed en opent de pull request. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Verplicht | Start het bovenste item, keurt het plan goed en opent de pull request. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Verplicht | Kiest items in de iteratieplanning, start een item, keurt het plan goed en opent de pull request. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. De [bezorg-agent](../naslag/begrippen.md#bezorg-agent) bouwt. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je geeft de ontwikkelblik bij het [verfijnen](../naslag/begrippen.md#verfijnen). Dat doe je alleen als het team in de [wizard](../naslag/begrippen.md#wizard) koos dat mensen het concept meelezen. Anders doet een [verse agent](../naslag/begrippen.md#verse-agent) het.
- In [Scrum](../naslag/begrippen.md#scrum) schat je de omvang van een item in de Sprint Planning.

## Wat je doet bij de overdracht

- Je krijgt het item met alles wat de [overdracht](../naslag/begrippen.md#overdracht) schreef.
- Je pakt het op volgens de regel van je werkproces.
- Vind je een gat, dan stuur je het terug: `return <key> <reden>`.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je beantwoordt de technische vragen en keurt het plan goed. | De agent stelt de vragen en maakt het plan. |
| Build | Bij een regel met hoog risico keur je goed dat de test vast komt te staan. Daarna mag de agent die test niet meer aanpassen. | De agent schrijft eerst een test en dan de code. |
| Verify | Je leest het [eindverslag](../naslag/begrippen.md#eindverslag) en typt `pr <key>`. Je verwerkt het reviewcommentaar. Je keurt de pull request van een ander goed. | De agent draait alle tests, [verborgen tests](../naslag/begrippen.md#verborgen-tests) en een [mutatiecheck](../naslag/begrippen.md#mutatiecheck). Een verse agent kijkt de code na. |
| Release en Learn | Geen vaste taak. | - |

## Wat je beslist

- het plan
- de vergrendeling van een test met hoog risico
- het openen van de pull request
- terugsturen naar de [Product Owner](../naslag/begrippen.md#product-owner)
- als reviewer: de pull request van een ander

Je woorden, de beslissingswoorden die jij typt: `ok`, `change <tekst>`, `return <key> <reden>`, `pr <key>`, `putback <key>` (alleen Kanban), goedkeuren in de pull request. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Er staat een klaar item en jij hebt plek | Typ `/flow <key>` (gepland). Vandaag: `/dev-flow:build <key>`. | Het bord | In progress (Scrumban: Design) |
| De agent toont het plan | Typ `ok`, `change` of `return <key> <reden>` | Het werkverslag `run.md` in `docs/work/` | Geen (blijft in In progress) |
| Het eindverslag is klaar | Typ `pr <key>` | De pull request, met de tekst uit het eindverslag | In review |
| De reviewer vraagt een wijziging, of [CI](../naslag/begrippen.md#ci) is rood | Laat de agent repareren. Kanban: typ daarna opnieuw `pr <key>`. | Dezelfde pull request | In progress (Scrumban: Build) |
| Een regel van het item klopt niet | Typ `return <key> <reden>` | Een reactie "return" op het item | [Refining](../naslag/begrippen.md#refining) |
| Het plan botst met het ontwerp (Scrumban) | Ga terug naar het ontwerp | Het ontwerpbestand, of een ADR (een korte notitie over een ontwerpbesluit) in `docs/decisions/` | Design |
| Je vindt een fout in andere code | Kies: in deze [run](../naslag/begrippen.md#run) oplossen of een nieuw item | Het [flowbestand](../naslag/begrippen.md#flowbestand), onder "## Found" | Geen |

## Voordat je pr typt

Het eindverslag van de agent moet dit tonen:

- alle tests groen, ook de verborgen tests van een verse agent
- de uitslag van de mutatiecheck
- de review van een verse agent zonder blokkerende bevinding
- bij groot werk: de [securityreview](../naslag/begrippen.md#securityreview) zonder open bevinding Critical of High
- de documentatie van de wijziging is bijgewerkt

Daarna draaien in CI de verplichte checks. Pas als die groen zijn, kan een andere developer samenvoegen.

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- past de documentatie van de wijziging aan
- doet de reparatierondes

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/flow <key>` | Een item oppakken en verder brengen (gepland) |
| `/dev-flow:build` | Één item bouwen van ticket tot geteste [commits](../naslag/begrippen.md#commit) |
| `/dev-flow:review-comments` | Reviewcommentaar verwerken |
| `/dev-team:deliver-story` | Een groot of risicovol item bouwen met het agentteam: een klein team van agents. Lees [Welke agents er zijn](ai-agent.md). |
| `/dev-team:process-review` | Reviewcommentaar van een teamrun verwerken |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

Alleen: je hebt alle rollen, en een CI-check met een verse agent vervangt de tweede persoon. In een team van 2 tot 3 mensen ben je ook Tech Lead en DevOps, of Test Engineer en [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). Je bent dan de reviewer van je collega.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Kanban noemt je teamlid (`member`). Scrum met AI, Scrumban en Agile noemen je developer (`dev`). De reviewer (`reviewer`) is een andere developer. In het autonome proces doet de bezorg-agent deze stappen.

</details>

## Lees verder

- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
