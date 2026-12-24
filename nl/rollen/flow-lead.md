---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Flow lead / Scrum Master
---

# Flow lead / Scrum Master: wat je doet en wat je beslist

> **In het kort**
>
> * Je neemt geen productbesluit.
> * De agent maakt het dagelijkse [bordoverzicht](../naslag/begrippen.md#bordoverzicht) en de metingen.
> * Een wijziging van een limiet of regel beslis je samen met het team, via een [pull request](../naslag/begrippen.md#pull-request).

Hier lees je wat je als Flow lead / Scrum Master doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je houdt het proces werkend en beter: de vaste momenten, de stroom van het werk en het wegnemen van blokkades.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Verplicht | Leidt het Kanban-overleg en de [flowreview](../naslag/begrippen.md#flowreview), en pakt blokkades aan. Dat mag een [developer](../naslag/begrippen.md#developer) zijn. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Verplicht | Leidt de vaste momenten en de [retrospective](../naslag/begrippen.md#retrospective), en pakt blokkades aan. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Verplicht | Leidt het bordoverleg en de retrospective, en wijzigt een limiet samen met een [reviewer](../naslag/begrippen.md#reviewer). Dat mag de [Product Owner](../naslag/begrippen.md#product-owner) of een developer zijn. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Niet van toepassing | Bestaat niet. Iemand uit het team leidt de review en de retrospective, om de beurt. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. De [proceseigenaar](../naslag/begrippen.md#proceseigenaar) leidt de [autonomie-review](../naslag/begrippen.md#autonomie-review). |

Nu volg je een [item](../naslag/begrippen.md#item) door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je let op de [kolomlimiet](../naslag/begrippen.md#kolomlimiet) van [Refining](../naslag/begrippen.md#refining) en op de [verfijnstop](../naslag/begrippen.md#verfijnstop) van Ready.
- Je leidt het [aanvullen](../naslag/begrippen.md#aanvullen) of de planning.

## Wat je doet bij de overdracht

- Geen taak. Met het team ben je eigenaar van de [vier getallen van het backlog-deel](../02-de-backlog.md): de limieten voor Refining en Ready.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Elke fase | Je leidt het dagoverleg, je pakt blokkades aan en je leidt de review en de retro. | De agent maakt het dagelijkse bordoverzicht, rekent de metingen uit en maakt de lijst "wacht op een persoon". |

## Wat je beslist

- samen met het team: een wijziging van een regel of een limiet

Je woorden, de beslissingswoorden die jij typt: goedkeuren van de pull request met de wijziging. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Een item is geblokkeerd | Help de blokkade op te lossen | De [vlag](../naslag/begrippen.md#vlag) "geblokkeerd" met de reden op het item | Geen |
| Een limiet of regel moet anders | Stel het voor in de retro | Een pull request op `.claude/process.json` | Geen |
| De retro levert acties op | Zet ze als [klus-items](../naslag/begrippen.md#klus) klaar | Klus-items met het [label](../naslag/begrippen.md#label) `retro` | [Backlog](../naslag/begrippen.md#backlog) |

## Wat de agent voor je doet

Wat de agent voor je doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `work-process:board` | Het bordoverzicht (gepland) |
| `work-process:cycle` | Planning, review en retro (gepland) |
| `work-process:process-setup` | Het proces aanpassen (gepland) |
| `/setup` | Het project inrichten |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen doen de developers dit om de beurt. In een team van 4 tot 9 mensen combineert een developer deze rol.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Scrum met AI: Scrum Master. Kanban: Service Delivery Manager. Scrumban: flow lead. Agile: de facilitator van het team, om de beurt. Autonoom: de proceseigenaar.

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
