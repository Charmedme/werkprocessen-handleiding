---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Release Manager
---

# Release Manager: wat je doet en wat je beslist

> **In het kort**
>
> * Je geeft de Go voor productie: het besluit dat de wijziging live mag. Go is hier geen programmeertaal. Dat is de laatste check van een mens.
> * De agent maakt het [releaseverslag](../naslag/begrippen.md#releaseverslag) en stopt bij jou.
> * Gaat het mis na de release, dan kies je: oplossen of terugdraaien.

Hier lees je wat je als Release Manager doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je beslist of en wanneer een groep samengevoegde wijzigingen naar productie gaat, op basis van het bewijs.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Verplicht | Geeft de Go voor productie, per release. Dat mag de [Product Owner](../naslag/begrippen.md#product-owner) zijn. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Verplicht | Geeft de Go voor productie, per release. Is ook de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Verplicht | Geeft de Go voor productie, per release. Dat mag de Product Owner zijn. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Verplicht | Geeft de Go voor productie, per release. Dat mag de Product Owner zijn. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Verplicht | Geeft de Go op de git-server, per [item](../naslag/begrippen.md#item). Keurt bij een hotfix ook het onderzoek goed ([check 1](../naslag/begrippen.md#check-1)). |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Geen taak.

## Wat je doet bij de overdracht

- Geen taak.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Release | Je leest het releaseverslag en typt `go`, `no-go` of `rollback`. | De agent maakt het verslag met de items, de notities en de [vlaggen](../naslag/begrippen.md#vlag). Ook de stappen om terug te draaien en de [controle na de release](../naslag/begrippen.md#controle-na-de-release) staan erin. |
| Learn | Je bekijkt hoe vaak een release misgaat. | De agent rekent het percentage uit. |

## Wat je beslist

- de Go voor productie
- [no-go](../naslag/begrippen.md#no-go) met een reden
- terugdraaien na een mislukte controle
- in Autonoom, bij een hotfix: het onderzoek van de agent goedkeuren of een nieuw onderzoek vragen

Je woorden, de beslissingswoorden die jij typt: `go <key of release>`, `no-go <reden>`, `rollback <key>`, `rollback <key> revert`. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Werk staat klaar voor release | Lees het releaseverslag en typ `go <key>` of `no-go <reden>` | Het releaseverslag `docs/releases/<versie-of-datum>.md` | [Done](../naslag/begrippen.md#done) (Scrum met AI: [Released](../naslag/begrippen.md#released)) |
| De controle na de release is rood | Typ `rollback <key>` of `rollback <key> revert` | Het releaseverslag en een reactie op het item | Geen (vlag "rolled back"). Na een [revert](../naslag/begrippen.md#revert): [Removed](../naslag/begrippen.md#removed). |
| Een [feature flag](../naslag/begrippen.md#feature-flag) staat aan | Controleer of er een item is om de flag later weg te halen | Het releaseverslag | Geen |
| Je werkt met het autonome proces | Controleer de oefendatum van het terugdraaien: de datum waarop het team het terugdraaien voor het laatst oefende | De instellingen van de [wizard](../naslag/begrippen.md#wizard) | Geen |
| Je zoekt de releasenotities | Lees het releaseverslag | Het releaseverslag en `CHANGELOG.md` | Geen |

Het releaseverslag noemt elke feature flag met een item om hem weg te halen. Voor het autonome proces eist de wizard een job om terug te rollen, met de datum van de laatste oefening.

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- schrijft de releasenotities
- maakt het wijzigingsverslag

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/dev-docs:doc-changelog` | Releasenotities en changelog |
| `prepare-release` | Het releaseverslag (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

Je bent de persoon met naam die de Go geeft. In een klein team kan dat de Product Owner zijn. In een team van 4 tot 9 mensen combineert de Tech Lead of de Product Owner deze rol.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

In Scrum met AI ben je ook de incident-eigenaar. Een externe goedkeuringsraad (een groep buiten het team die elke release goedkeurt) werkt volgens [DORA](../naslag/begrippen.md#dora) slechter. Daarom is de Go één persoon uit het team, met een klaar bewijspakket. Dat zijn de stukken die laten zien dat de wijziging klaar is, zoals het [releaseverslag](../naslag/begrippen.md#releaseverslag).

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
