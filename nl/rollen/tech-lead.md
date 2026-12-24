---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Tech Lead / Architect
---

# Tech Lead / Architect: wat je doet en wat je beslist

> **In het kort**
>
> * Je keurt het technische ontwerp goed als een [item](../naslag/begrippen.md#item) een "Architecture signal" heeft.
> * De agent maakt een ontwerp met minstens 2 opties en schrijft de ADR (een korte notitie over een ontwerpbesluit).
> * Bij de [overdracht](../naslag/begrippen.md#overdracht) keur je niets goed.

Hier lees je wat je als Tech Lead / Architect doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je houdt het ontwerp van het systeem gezond. Je bent eigenaar van de technische besluiten die moeilijk terug te draaien zijn.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Keurt een technisch ontwerp goed, alleen bij een ontwerpbesluit. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Keurt een technisch ontwerp goed, alleen bij een architectuursignaal. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Keurt een technisch ontwerp goed, en een plan bij groot werk. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Keurt een technisch ontwerp goed, alleen bij een architectuursignaal. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Verplicht | Bepaalt de regels, de grenzen en de [noodstop](../naslag/begrippen.md#noodstop), leidt de [autonomie-review](../naslag/begrippen.md#autonomie-review) en bouwt een [hotfix](../naslag/begrippen.md#hotfix) met de agent. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Bij groot werk geef je technische feiten voor de stap "de feiten opzoeken" van het [backlog-deel](../02-de-backlog.md#de-zeven-stappen-van-verzoek-tot-klaar-item).
- Wie het [verfijnen](../naslag/begrippen.md#verfijnen) nakijkt, zet "Architecture signal: yes" op het item als het item de opbouw van het systeem raakt.
- Je keurt geen item goed.

## Wat je doet bij de overdracht

- Geen taak. Het [signaal](../naslag/begrippen.md#signaal) zegt dat jouw [beslismoment](../naslag/begrippen.md#beslismoment) later komt.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je kiest een optie en keurt het ontwerp goed met `design <key>`. Bij groot werk keur je ook het plan goed. | De agent maakt het ontwerp met minstens 2 opties, een kritische review door een tweede agent en de ADR-tekst. |
| Build en Verify | Je kijkt de kern van de code na. | De agent bouwt en meldt afwijkingen van het ontwerp. |
| Learn | Gebeurt een fout vaker, dan maak je er een regel of een check van, zodat de fout niet terugkomt. | De agent zoekt patronen in de bevindingen. |

## Wat je beslist

- de gekozen optie van een ontwerp
- een nieuw package of een nieuwe service
- de goedkeuring van het technische ontwerp

Je woorden, de beslissingswoorden die jij typt: `design <key>`, `change <tekst>`. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Een item met "Architecture signal: yes" is opgepakt | Kies een optie en typ `design <key>` | Een ADR in `docs/decisions/` | Geen (blijft in de bouwkolom) |
| Een nieuw package of een nieuwe service is nodig | Keur het goed of af | Het ontwerp en de ADR | Geen |
| Een fout komt vaker terug | Maak er een regel of check van | Een [klus-item](../naslag/begrippen.md#klus), met een [pull request](../naslag/begrippen.md#pull-request) | [Backlog](../naslag/begrippen.md#backlog) |

Een ADR (architecture decision record) is een korte notitie over één ontwerpbesluit. Na je goedkeuring zet de agent de regel "Accepted:" in de ADR.

## Wat de agent voor je doet

Wat de agent voor je doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/dev-docs:doc-adr` | Een besluit vastleggen als ADR |
| `/dev-team:team-decisions` | Teambesluiten en het besluitenoverzicht |
| `/dev-stack:api-design` | Een API-contract ontwerpen |
| `/setup` | Het project inrichten |
| `tech-design` | Een technisch ontwerp maken (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen combineer je deze rol met [developer](../naslag/begrippen.md#developer) en DevOps. In een team van 4 tot 9 mensen is Tech Lead een aparte rol. Je bent vaak ook QA Engineer of [Release Manager](../naslag/begrippen.md#release-manager).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

In het autonome proces ben je de [proceseigenaar](../naslag/begrippen.md#proceseigenaar).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
