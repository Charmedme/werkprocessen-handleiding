---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Technical Writer
---

# Technical Writer: wat je doet en wat je beslist

> **In het kort**
>
> * De agent schrijft, met de taalchecker: een script dat de tekst toetst aan de schrijfregels.
> * Jij beslist wat het project naar gebruikers publiceert, als het project wil dat een persoon dat beslist.
> * Elke release krijgt een notitie per [item](../naslag/begrippen.md#item).

Hier lees je wat je als Technical Writer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je maakt de documentatie die gebruikers en [developers](../naslag/begrippen.md#developer) nodig hebben: juist en makkelijk te vinden.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. De agent schrijft de releasenotities. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Op verzoek: de teksten van een scherm voor een item met schermwerk.

## Wat je doet bij de overdracht

- Geen taak.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Build | Je werkt de documentatie bij die door de wijziging verouderd is. | De agent schrijft de nieuwe tekst. |
| Verify | Je laat de taalcheck draaien. | De agent draait de taalchecker. |
| Release | Je zorgt voor een releasenotitie per item en de changelog. | De agent schrijft de notities. |
| Learn | Mist er documentatie, dan wordt dat een item. | De agent stelt het item voor. |

## Wat je beslist

- wat het project naar gebruikers publiceert, als het project wil dat een persoon dat beslist

Je woorden: geen. Als deze rol typ je geen eigen beslissingswoord. Een beslissingswoord is het korte woord waarmee een persoon een besluit vastlegt, zoals `ready` of `go`. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Een wijziging maakt documentatie oud | Laat de agent de tekst bijwerken | Dezelfde [pull request](../naslag/begrippen.md#pull-request) als de wijziging | Geen |
| Een release komt eraan | Controleer de releasenotities | Het [releaseverslag](../naslag/begrippen.md#releaseverslag) en `CHANGELOG.md` | Geen |
| Je ziet een gat in de documentatie | Meld het als item | Een nieuw item | [Backlog](../naslag/begrippen.md#backlog) |

## Wat de agent voor je doet

Wat de agent voor je doet, staat per fase in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht).

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/dev-docs:doc-howto` | Een handleiding of runbook |
| `/dev-docs:doc-tutorial` | Een les voor beginners |
| `/dev-docs:doc-reference` | Naslag |
| `/dev-docs:doc-explanation` | Uitleg |
| `/dev-docs:doc-changelog` | De changelog |
| `/dev-docs:doc-ui-text` | Teksten in de interface |
| `/dev-docs:update-docs` | De hele set documentatie nakijken |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een klein team doet een agent het werk en beslist een persoon met naam. Geen werkproces geeft deze rol een eigen naam in het [procesbestand](../naslag/begrippen.md#procesbestand).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

Het is een rol van de developer of van een agent.

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
