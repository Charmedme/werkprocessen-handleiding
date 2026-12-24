---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Test Engineer
---

# Test Engineer: wat je doet en wat je beslist

> **In het kort**
>
> * Er is geen aparte testkolom op het [bord](../naslag/begrippen.md#bord). Jij zet geen status.
> * Je kijkt naar het product: dit [item](../naslag/begrippen.md#item), deze build.
> * Een [verse agent](../naslag/begrippen.md#verse-agent) geeft de testblik en schrijft de [verborgen tests](../naslag/begrippen.md#verborgen-tests).
> * Je lost zelf niets op: een fout wordt een [bug-item](../naslag/begrippen.md#bug), een gat wordt een vraag aan de [Product Owner](../naslag/begrippen.md#product-owner).

Hier lees je wat je als Test Engineer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je ontwerpt en draait tests om fouten te vinden en om te laten zien wat het product doet.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een verse agent de testblik. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een verse agent de testblik. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een verse agent de testblik. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een verse agent de testblik. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. De [review-agent](../naslag/begrippen.md#review-agent) doet de teststappen. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je geeft de testblik bij het [verfijnen](../naslag/begrippen.md#verfijnen). Je zoekt een voorbeeld net onder, precies op en net boven elke grens. Bij een leeftijdsgrens van 18 zijn dat 17, 18 en 19. Je zoekt woorden met twee betekenissen en ontbrekende waarden.
- Een verse agent geeft deze blik. Jij leest het concept van het item mee, als het team dat in de [wizard](../naslag/begrippen.md#wizard) koos.

## Wat je doet bij de overdracht

- Geen besluit. Jouw blik zit in de [checklist van de overdracht](../03-de-overdracht.md#wat-er-moet-kloppen-voor-ready): het item is compleet en klein genoeg.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je kiest een testtechniek per regel in het plan. | De agent zet de testtechniek in het plan. |
| Build | Je laat de verborgen tests schrijven door iemand die niet bouwde. | Een verse agent schrijft de verborgen tests. |
| Verify | Je doet bij groot werk een verkennende testsessie met een vooraf gekozen doel. | De agent noteert de sessie en schrijft een concept van een bug-item. |
| Learn | Je maakt een test voor elke soort fout die doorglipte. | De agent zoekt de soort fout. |

## Wat je beslist

- welk risico een persoon test
- samen met de Product Owner: of een fout de release tegenhoudt

Je woorden: geen. Als deze rol typ je geen eigen beslissingswoord. Een beslissingswoord is het korte woord waarmee een persoon een besluit vastlegt, zoals `ready` of `go`. Een fout meld je als bug-item. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het bord staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| De agent verfijnt een item | Geef de testblik, of laat de verse agent dat doen | De verfijnronde | Geen (blijft in [Refining](../naslag/begrippen.md#refining)) |
| Je vindt een fout | Meld een bug-item | Het nieuwe bug-item | [Backlog](../naslag/begrippen.md#backlog) |
| Een criterium heeft geen test | Stel een vraag aan de Product Owner | Een reactie op het item | Geen |
| Je wilt de testuitslag zien | Lees het [eindverslag](../naslag/begrippen.md#eindverslag) van de bouw | Het eindverslag van de bouw | Geen |
| Je doet een verkennende testsessie | Werk met een vooraf gekozen doel en noteer de tijd | Nog niet vastgelegd in het ontwerp | Geen |

Een productvraag gaat als reactie naar de Product Owner. De [pull request](../naslag/begrippen.md#pull-request) krijgt de tekst van het eindverslag. Na de release komt een reactie met de resultaten op het item.

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- draait de [mutatiecheck](../naslag/begrippen.md#mutatiecheck)

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/test-stack:dotnet-testing` | Tests voor .NET schrijven |
| `/dev-flow:build` | De bewijsstap van de bouw |
| `/product-flow:bug-item` | Een fout melden |
| `/product-flow:example-mapping` | Voorbeelden per regel |
| `quality-check` | Een kwaliteitscheck (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen is dit een rol van een [developer](../naslag/begrippen.md#developer). In een team van 4 tot 9 mensen is het soms een aparte rol. Dat hangt af van het risico van het product. Geen werkproces geeft deze rol een eigen naam in het [procesbestand](../naslag/begrippen.md#procesbestand).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Test Engineer en QA Engineer zijn twee rollen. De Test Engineer kijkt naar het product. De QA Engineer kijkt naar het proces.

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
