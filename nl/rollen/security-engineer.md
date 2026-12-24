---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Security Engineer
---

# Security Engineer: wat je doet en wat je beslist

> **In het kort**
>
> * Blijft een beveiligingsrisico open, dan accepteert een persoon met naam dat risico.
> * Een [verse agent](../naslag/begrippen.md#verse-agent) doet één [securityreview](../naslag/begrippen.md#securityreview) van de hele wijziging.
> * In het autonome proces past een [item](../naslag/begrippen.md#item) met een hoog risico niet.

Hier lees je wat je als Security Engineer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je vindt en verkleint het beveiligingsrisico in het ontwerp en in de code.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de securityreview. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de securityreview. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de securityreview. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de securityreview. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. Werk met een beveiligingsrisico bouwt de [proceseigenaar](../naslag/begrippen.md#proceseigenaar) met de agent, in een [sessie met toezicht](../naslag/begrippen.md#sessie-met-toezicht). |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Je zet het securitysignaal en de [risicoklasse](../naslag/begrippen.md#risicoklasse) op het item.
- In het autonome proces maakt een hoge risicoklasse het item ongeschikt voor dat proces.

## Wat je doet bij de overdracht

- Geen taak. Het [signaal](../naslag/begrippen.md#signaal) staat op het item.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je accepteert elk open risico met je naam. | De agent maakt een lijst van dreigingen: manieren waarop iemand het systeem kan misbruiken. Voor elke dreiging die het team accepteert, schrijft de agent één eis. |
| Verify | Je beslist over de ernst als de agent en de [developer](../naslag/begrippen.md#developer) het oneens zijn. | Een verse agent doet één securityreview. Er mag geen open bevinding Critical of High zijn. |
| Learn | Je maakt van een [incident](../naslag/begrippen.md#incident) een regel. | De agent schrijft het concept van de regel. |

## Wat je beslist

- het accepteren van een risico
- de ernst als de agent en de developer het oneens zijn

Je woorden: geen. Als deze rol typ je geen eigen beslissingswoord. Een beslissingswoord is het korte woord waarmee een persoon een besluit vastlegt, zoals `ready` of `go`. Je acceptatie staat in het ontwerp. Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Het ontwerp heeft een open risico | Accepteer het risico met je naam, of laat het oplossen | Het ontwerp | Geen |
| De securityreview vindt iets | Bepaal de ernst als de agent en de developer het oneens zijn | Het reviewbestand van de security-reviewer | Geen |

Elke eis staat als check in `spec.md`: het bestand van de bouw met de [Behaviour spec](../naslag/begrippen.md#behaviour-spec) van het item. Er mag geen open bevinding Critical of High zijn.

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- schrijft de eisen als checks in de spec

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/dev-stack:secure-coding` | Securityregels voor servercode |
| `/frontend-stack:web-security` | Securityregels voor de browser |
| `dev-team:security-reviewer` | De agent voor de securityreview |
| `tech-design` | De dreigingen in het ontwerp (gepland) |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een klein team doet een agent het werk en accepteert een persoon met naam het risico. Geen werkproces geeft deze rol een eigen naam in het [procesbestand](../naslag/begrippen.md#procesbestand).

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

In het autonome proces doet de [review-agent](../naslag/begrippen.md#review-agent) de stappen van de review.

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
