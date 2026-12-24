---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Beslissingswoorden
---

# Beslissingswoorden

> **In het kort**
>
> * Je beslist met één woord aan het begin van je antwoord. Daarna mag vrije tekst.
> * De woorden zijn Engels en in elk werkproces gelijk. "ja", "nee" en "oke" tellen als yes, no en ok.
> * Een [hook](begrippen.md#hook) schrijft elk woord in het [logboek van besluiten](begrippen.md#logboek-van-besluiten) (`.work-process/decisions.jsonl`).

Elke keer dat jij beslist, typ je één woord. Op deze pagina vind je elk woord: wie het gebruikt, wanneer, en wat er daarna gebeurt. Houd de pagina bij de hand als de [agent](begrippen.md#ai-agent) je om een besluit vraagt.

## Zo gebruik je een woord

Zet een [key](begrippen.md#key) achter het woord als het bericht over meer [items](begrippen.md#item) kan gaan. De key is de vaste code van het item, zoals `SHOP-12`. In de [tracker](begrippen.md#tracker) typ je hetzelfde woord als reactie op het item, met een dubbele punt: `remove: <reden>`. Een goedkeuring van een pull request of van een omgeving typ je niet. Daarvoor klik je op de knop op de git-server.

## Alle woorden op een rij

De tabel toont elk woord, met wie het gebruikt, wanneer en wat er gebeurt. "De persoon van het moment" is de persoon die de agent op dat moment om een besluit vraagt. De kolom Wanneer noemt het [beslismoment](begrippen.md#beslismoment). Alle momenten staan in [De weg van een verzoek naar productie](../01-hoe-het-werkt.md#de-beslismomenten-van-een-klein-item).

| Woord | Wie | Wanneer | Wat er gebeurt |
|---|---|---|---|
| `ok` | De persoon van het moment | Doel, open vragen, plan, [wizard](begrippen.md#wizard) | De agent neemt elk aanbevolen antwoord over |
| `yes`, `no` | De persoon van het moment | Elke ja-of-neevraag | De agent doet de stap, of niet. Een voorbeeld is een post in de tracker. |
| `skip` | Product Owner, developer | Doel, plan | De agent slaat de vragenronde over. Het [flowbestand](begrippen.md#flowbestand) noteert wie en wanneer. |
| `change <tekst>` | De persoon van het moment | Ready, plan, ontwerp, [eindcontrole](begrippen.md#eindcontrole), Go | De agent past het werk aan. De tekst zegt wat anders moet. |
| `stop` | De persoon van het moment | Elk moment | De agent stopt de flow. De stand blijft bewaard. |
| `route <route>` | [Product Owner](begrippen.md#product-owner), [incident-eigenaar](begrippen.md#incident-eigenaar) | Doel, [incident](begrippen.md#incident) | Het item krijgt een andere [route](begrippen.md#route). Bij een incident zegt `route fix`: dit is geen incident. Het item gaat dan als gewone fix verder, niet als hotfix. |
| `ready <key>` | Product Owner | [Overdracht](begrippen.md#overdracht) | Het item gaat naar [Ready](begrippen.md#ready): het is goedgekeurd en klaar om te bouwen |
| `split <key>` | Product Owner | Overdracht | De agent maakt kleinere items |
| `park <key>` | Product Owner | Overdracht, stoppen | Het item gaat terug naar [Backlog](begrippen.md#backlog). Gestart werk blijft op de branch. |
| `commit <keys>` | Product Owner (volgorde), developers (keuze) | Planning, [aanvullen](begrippen.md#aanvullen) | Let op: dit is geen git-commit. De items gaan naar [Next](begrippen.md#next), de [sprint](begrippen.md#sprint) of de [iteratie](begrippen.md#iteratie). In Scrumban starten de items het verfijnen. |
| `design <key>` | [UX Designer](../rollen/ux-designer.md), [Tech Lead](../rollen/tech-lead.md) | Ontwerp | Het ontwerp is goedgekeurd |
| `return <key> <reden>` | Developer, Product Owner | Plan, eindcontrole, stoppen | Het item gaat terug naar [Refining](begrippen.md#refining) |
| `putback <key>` | Developer | Alleen [Kanban](begrippen.md#kanban) | Het item gaat terug naar Next, zonder wijziging |
| `pr <key>` | Developer | Eindcontrole | De agent pusht en opent de pull request |
| `go <key>` of `go <release>` | [Release Manager](begrippen.md#release-manager) | [Go](begrippen.md#go) | Het besluit dat de wijziging live mag. Go is hier geen programmeertaal. De [pipeline](begrippen.md#pipeline) rolt uit naar productie. |
| `no-go <reden>` | Release Manager | Go | De pipeline rolt niet uit. Lees [No-go](begrippen.md#no-go). |
| `rollback <key>` | Release Manager, incident-eigenaar | Na een rode controle | De pipeline rolt terug: een [rollback](begrippen.md#rollback). Een nieuw bug-item lost daarna de oorzaak op met een nieuwe fix. Met `revert` erachter haalt een nieuwe pull request de wijziging uit main: een [revert](begrippen.md#revert). |
| `expedite <key>` | Incident-eigenaar | Incident | De [hotfix](begrippen.md#hotfix) krijgt voorrang. Een tweede hotfix: `expedite <key> over <eerste key>`. |
| `remove <key> <reden>` | Product Owner, of de incident-eigenaar bij een hotfix | Stoppen | Het item gaat naar [Removed](begrippen.md#removed) |
| `verdict <key> go`, `clarify` of `kill` | Product Owner | [Spike](begrippen.md#spike), leren | De spike of het product gaat door, krijgt meer uitleg of stopt |
| `accept <key>` | Product Owner | Review, leren | De Product Owner aanvaardt een resultaat of een bevinding |
| `express`, `details`, `apply <n>`, `verify`, `undo` | De persoon die `/setup` draait | Wizard | De wizard kiest de korte weg, toont details, voert een [serverinstelling](begrippen.md#serverinstelling) uit, bewijst de checks of draait terug |

> **Let op**
>
> Als je niet antwoordt, gebeurt er niets. De agent neemt nooit zelf een besluit.

Bron: de gemeenschappelijke kern en de procesbestanden van de werkprocessen.
