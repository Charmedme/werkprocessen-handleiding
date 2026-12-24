---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een bug melden
---

# Een bug melden

> **In het kort**
>
> * Wie: iedereen: een gebruiker, een tester of een [developer](../naslag/begrippen.md#developer). De [Product Owner](../naslag/begrippen.md#product-owner) beslist.
> * Wanneer: als je een fout ziet die productie nu niet schaadt.
> * Wat je nodig hebt: een beschrijving van wat er gebeurt en wat er had moeten gebeuren.
> * Resultaat: een [bug-item](../naslag/begrippen.md#bug) dat de Product Owner kan goedkeuren.

Zie je een fout? Dan wil je dat iemand hem oplost. Op deze pagina meld je de fout zo dat de Product Owner er direct mee verder kan.

Schaadt de fout productie nu? Volg dan [Een hotfix uitbrengen](hotfix.md).

## De stappen in drie regels

Eerst de stappen in het kort. Daarna lees je wat je bij elke stap doet en ziet.

1. Beschrijf de fout aan de [agent](../naslag/begrippen.md#ai-agent).
2. Controleer het concept van het bug-item.
3. Laat de Product Owner het item goedkeuren met `ready <key>`. Het item is dan klaar om te bouwen.

## Stap voor stap

1. Typ de fout in gewone woorden, bijvoorbeeld: `Het btw-bedrag op de factuur is fout bij korting`.

   Wat je ziet: de agent start `/flow` (gepland) met de [route](../naslag/begrippen.md#route) bug: de weg voor een bug-item. Het verzoek staat in **[Backlog](../naslag/begrippen.md#backlog)**.
2. Beantwoord de korte vragen van de agent over wat er gebeurt en wat er moet gebeuren. Of typ `ok`.
3. Lees het concept. Een bug-item heeft vier delen. Het noemt de regel die de fout breekt en wat er nu gebeurt. Ook staat erin wat er moet gebeuren en wat niet mag veranderen. Met "de regel" bedoelen we een regel van het gewenste gedrag in de [Behaviour spec](../naslag/begrippen.md#behaviour-spec), niet een regel code.
4. Ben je niet de Product Owner? Wacht dan op de Product Owner.

   Wat je ziet: na één werkdag staat het item in het [bordoverzicht](../naslag/begrippen.md#bordoverzicht) onder "wacht op een persoon".
5. De Product Owner typt `ready <key>`. De [key](../naslag/begrippen.md#key) is de vaste code van het item, zoals `SHOP-20`. Het bug-item gaat naar **[Ready](../naslag/begrippen.md#ready)**: de kolom met items die klaar zijn om te bouwen.

Vind je de fout tijdens het werk aan een ander item? Dan vraagt de agent: "in deze run of een nieuw item?". Een [run](../naslag/begrippen.md#run) is de werkgang van de agent aan dat andere item. De developer van dat item kiest. Kies je een nieuw item, dan schrijft de agent een apart bug-item.

Is het bug-item klaar? Hoe een bug daarna door je werkproces gaat, en welke git-stappen erbij horen, staat in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md).

## Controleren of het werkt

- Het bug-item staat in de [tracker](../naslag/begrippen.md#tracker) met het [label](../naslag/begrippen.md#label) `spec:draft` (nog niet goedgekeurd). Na `ready` heeft het het label `spec:ready` (goedgekeurd).
- In de tracker staat het item in **Backlog**, **[Refining](../naslag/begrippen.md#refining)** of **Ready**.

## Terugdraaien

De Product Owner typt `remove <key> <reden>`. Het item gaat naar **[Removed](../naslag/begrippen.md#removed)**: de uitgang voor een item dat niet nodig is. Removed is geen kolom op het bord.
