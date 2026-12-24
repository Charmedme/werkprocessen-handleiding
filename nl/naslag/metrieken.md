---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Metrieken per werkproces
---

# Metrieken per werkproces

![Een team kijkt naar een bord met een lijn en kaarten. Eén persoon verplaatst een kaart.](../illustraties/12Improve.png)

> **In het kort**
>
> * De [agent](begrippen.md#ai-agent) rekent de metrieken uit met een script. Niemand schat ze.
> * Het team gebruikt ze in de review en de [retro](begrippen.md#retrospective), nooit als eis om door te gaan.
> * Vergelijk de [doorlooptijd](begrippen.md#doorlooptijd) niet tussen [werkprocessen](begrippen.md#werkproces): elk werkproces start de klok op een ander moment.

Met metrieken zie je hoe het werk door het team stroomt, en waar het blijft hangen. Op deze pagina zie je welke metrieken elk werkproces gebruikt. Daarna lees je hoe de verwachte doorlooptijd ontstaat.

## Welke metrieken elk werkproces gebruikt

| Metriek | Wat het meet | Kanban | Scrum met AI | Scrumban | Agile | Autonoom |
|---|---|---|---|---|---|---|
| [Werk in uitvoering](begrippen.md#werk-in-uitvoering) | Aantal [items](begrippen.md#item) dat gestart is en niet klaar | ja | ja | ja | - | ja |
| [Doorvoer](begrippen.md#doorvoer) | Aantal klare items per week | ja | ja | ja | ja | ja |
| Leeftijd van een item | Tijd dat een gestart item al loopt | ja | ja | ja | ja | ja |
| Doorlooptijd | Tijd van start tot klaar | ja | ja | ja | ja | ja |
| Verwachte doorlooptijd | Tijd waarbinnen 85 van de 100 items klaar zijn, uit geschiedenis of een schatting | ja | ja | ja | optioneel | ja |
| Wachttijd voor review | Tijd dat een pull request op een reviewer wacht | ja | ja | ja | optioneel | - |
| Geblokkeerde tijd | Tijd dat items [geblokkeerd](begrippen.md#geblokkeerd) waren, met de reden | ja | ja | ja | - | - |
| Controle met de [wet van Little](begrippen.md#wet-van-little) | Verschil tussen de gemeten en de berekende doorlooptijd, achteraf (uitleg onder de tabel) | ja | - | ja | optioneel | - |
| Beslismomenten per item | Aantal keer dat een mens per item beslist | ja | - | - | - | ja |
| Weggehaald na de belofte | Aantal items dat na de belofte in [Next](begrippen.md#next) toch naar [Removed](begrippen.md#removed) ging | ja | - | - | - | - |
| Sprintdoel gehaald | Aantal sprints met het doel gehaald | - | ja | - | - | - |
| Niveau van Ready | Aantal klare items dat in de kolom [Ready](begrippen.md#ready) wacht | - | - | ja | - | - |
| Meegenomen items | Aantal items dat naar de volgende [iteratie](begrippen.md#iteratie) gaat | - | - | - | ja | - |
| Uitrolfrequentie | Aantal releases per periode | - | ja | - | ja | ja |
| Doorlooptijd van een wijziging | Tijd van commit tot productie | - | ja | - | - | ja |
| Percentage mislukte releases | Deel van de releases dat terug moest | - | ja | ja | ja | ja |
| Hersteltijd | Tijd van een mislukte release tot herstel | - | ja | - | optioneel | ja |
| Wachttijd voor [intake](begrippen.md#intake) en [Go](begrippen.md#go) | Tijd dat een item op een mens wacht | - | - | - | - | ja |
| Kosten van de agent per item | Kosten van de agents per item | - | - | - | - | ja |
| [No-go's](begrippen.md#no-go) | Aantal keer dat de Go nee is | - | - | - | - | ja |
| Doorgeglipte fouten | Aantal fouten dat na de release gevonden is | - | - | - | - | ja |
| Terug naar Refining | Aantal items dat terug moest naar [Refining](begrippen.md#refining) | - | - | - | - | ja |

Uitrolfrequentie, Doorlooptijd van een wijziging, Percentage mislukte releases en Hersteltijd zijn de vier metrieken van [DORA](begrippen.md#dora). Een voorbeeld van hersteltijd: een release breekt om 10.00 uur de betaalpagina, en om 10.40 uur werkt die weer. De hersteltijd is dan 40 minuten.

"optioneel" betekent: de [wizard](begrippen.md#wizard) biedt de metriek aan, maar hij staat niet standaard aan.

De Go is het besluit van de Release Manager dat een wijziging live mag. Go is hier geen programmeertaal.

De tabel toont de belangrijkste metrieken. Sommige werkprocessen hebben er nog meer, bijvoorbeeld een cumulatief stroomdiagram in [Kanban](begrippen.md#kanban). Dat is een grafiek die per dag toont hoeveel items in elke kolom staan. Die staan in de procesbeschrijving.

> **Let op**
>
> De wet van Little is een rekenregel: gemiddelde doorlooptijd = gemiddeld werk in uitvoering gedeeld door gemiddelde doorvoer. De regel klopt alleen over een afgelopen periode, en alleen als de aannames gelden. Daarom is het een controle achteraf, nooit een voorspelling. Een verschil van meer dan 20 procent bespreekt het team in de review.

Eén metriek vraagt meer uitleg: de verwachte doorlooptijd.

## Zo ontstaat de verwachte doorlooptijd

1. Heeft het team minstens 20 klare items van hetzelfde type, bijvoorbeeld story of bug? Dan is de verwachting de doorlooptijd waarbinnen 85 procent klaar was.
2. Zijn er minder items, dan geeft het team een schatting. Het bordoverzicht toont dan "best guess, no data": een schatting, nog zonder meting.
3. Na 20 klare items biedt de wizard de gemeten waarde aan.

Bron: de gemeenschappelijke kern en de procesbestanden van de werkprocessen.

De wet van Little komt uit de procesbeschrijving van Scrumban. Die noemt als bron Daniel Vacanti (Scrum.org, 2018).
