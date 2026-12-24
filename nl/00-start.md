---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Begin hier
---

# Werkprocessen met AI-agents

![Een team bij een bord. Mensen beslissen, twee AI-agents verplaatsen kaarten.](illustraties/01Cover.png)

> **In het kort**
>
> * Deze handleiding legt uit hoe je team met [AI-agents](naslag/begrippen.md#ai-agent) werkt, van idee tot productie.
> * Agents bereiden het werk voor, doen het werk en controleren het. Een mens neemt elk besluit.
> * Je kiest één van vijf [werkprocessen](naslag/begrippen.md#werkproces). Het [backlog-deel](naslag/begrippen.md#backlog-deel) en de [overdracht](naslag/begrippen.md#overdracht) zijn in elk werkproces gelijk.

## Voor wie is deze handleiding?

Je bouwt software, alleen of met een team, en je wilt AI-agents laten meewerken. Dan wil je weten wie wat doet, wanneer een mens beslist en hoe een idee veilig in productie komt. Deze handleiding neemt je daarin stap voor stap mee.

Je spreekt eerst met je team af hoe jullie samenwerken. Dat heet een werkproces. Het werkproces bepaalt:

- het ritme van het team, bijvoorbeeld een [sprint](naslag/begrippen.md#sprint) of een doorlopende stroom
- het [bord](naslag/begrippen.md#bord) met de [kolommen](naslag/begrippen.md#kolom) en de status van elk [item](naslag/begrippen.md#item)
- wie een item verplaatst, en wanneer
- waar informatie staat: in een veld van de [tracker](naslag/begrippen.md#tracker), in een reactie of in een bestand in de repository
- de harde checks: controles die een stap tegenhouden als iets niet klopt

Je kiest het werkproces één keer per project met de [wizard](naslag/begrippen.md#wizard) `/setup`. Daarna werk je met het commando `/flow`. Dat commando neemt een verzoek mee van idee tot productie.

> **Let op**
>
> Een onderdeel met "(gepland)" bestaat nog niet.

## Waar begin je?

Zoek je situatie in de tabel. Je ziet welke pagina je eerst leest en welke daarna.

| Je situatie | Begin met | Daarna |
|---|---|---|
| Je richt een project in | [Een project inrichten](howto/project-inrichten.md) | [Een werkproces kiezen](05-kies-je-werkproces.md) |
| Je werkt alleen | [Je eerste item, van idee tot live](06-eerste-item.md) | [Het werkproces Kanban](werkprocessen/kanban.md) |
| Je werkt in een team | [Een werkproces kiezen](05-kies-je-werkproces.md) | De pagina van jullie werkproces |
| Je hebt een rol in het team | De pagina van jullie werkproces, met de tabel van de rollen | [Wat elke rol doet](04-rollen.md) |
| Je meldt een fout | [Een bug melden](howto/bug-melden.md) | [Bug en hotfix per werkproces](git/bug-en-hotfix.md) |
| Productie is nu geraakt | [Een hotfix uitbrengen](howto/hotfix.md) | [Een wijziging terugdraaien](git/terugdraaien.md) |

## Tekens in de beelden

In de diagrammen en illustraties kom je steeds dezelfde tekens tegen:

- **De kleine robot** is de AI-agent, de helper. In een paar oudere illustraties is de agent nog een klein grijs blok met een blauwe stip.
- **De zwarte zeshoek** is een besluit van een mens.
- **Een stippellijn** is een [weg terug](naslag/begrippen.md#weg-terug), of een stap die er alleen soms is.

## Van verzoek tot productie

Elk verzoek gaat door dezelfde zes delen. Alleen het bouwen verschilt per werkproces. Bij drie delen beslist een mens: bij het doel, bij ready en bij de Go.

![Van verzoek tot productie: doel, item klaarmaken, ready, bouwen in jouw werkproces, Go, leren.](img/overzicht-kort.svg "Elk verzoek gaat door dezelfde delen. Een mens beslist bij het doel, bij ready en bij de Go.")

1. **Het doel.** De Product Owner bevestigt het doel en de [route](naslag/begrippen.md#route) van je verzoek. De Product Owner is de persoon die beslist wat het team bouwt.
2. **Het item klaarmaken.** De agent maakt van je verzoek een klein, duidelijk item met [acceptatiecriteria](naslag/begrippen.md#acceptatiecriterium). Dit deel heet het backlog-deel.
3. **Ready.** De Product Owner keurt het item goed met het woord `ready`. Dat woord betekent: het item is klaar om te bouwen. Deze stap heet de overdracht.
4. **Bouwen in jouw werkproces.** Het team pakt het item op en bouwt het. Dit deel heet het ontwikkeldeel. Hier verschillen de werkprocessen.
5. **De Go.** De [Release Manager](naslag/begrippen.md#release-manager) geeft de Go: het besluit van een mens dat de wijziging naar productie mag. Go is hier geen programmeertaal. De [pipeline](naslag/begrippen.md#pipeline) zet de wijziging live en controleert het resultaat.
6. **Leren.** Het team kijkt wat de wijziging opleverde. Elke bevinding wordt een nieuw item.

Lees verder: [De weg van een verzoek naar productie](01-hoe-het-werkt.md).

## Het bord en de backlog

Je team heeft één bord. Elke kaart is één item. De eerste drie kolommen, [Backlog](naslag/begrippen.md#backlog), [Refining](naslag/begrippen.md#refining) en Ready, zijn in elk werkproces gelijk. Daar maak je een idee klaar om te bouwen. Tussen Refining en Ready ligt de overdracht.

Lees verder: [Het backlog-deel](02-de-backlog.md) en [De overdracht](03-de-overdracht.md).

## Een werkproces kiezen

Er zijn vijf werkprocessen: Kanban, Scrum met AI, Scrumban, Standaard Agile en Autonoom. Ze verschillen in ritme, in rollen en in hoeveel de agent zelf mag doen. Drie vragen helpen je kiezen.

Lees verder: [Een werkproces kiezen](05-kies-je-werkproces.md).

## Rollen en besluiten

Een rol is een set taken, geen functietitel. Een AI-agent bereidt elk besluit voor. Een persoon met naam neemt het besluit door één woord te typen, bijvoorbeeld `ok` of `ready`. Welke persoon dat is, staat bij elk werkproces in de tabel van de rollen.

Lees verder: [Rollen en hun taken](04-rollen.md) en [De beslismomenten](01-hoe-het-werkt.md#de-beslismomenten-van-een-klein-item).

## Git en releases

Elk item krijgt een eigen [branch](naslag/begrippen.md#branch) en een [pull request](naslag/begrippen.md#pull-request). De wizard raadt een git-werkwijze aan die past bij je werkproces. Een git-werkwijze is de afspraak welke branches er zijn en hoe een release ontstaat.

Lees verder: [Git in de werkprocessen](git/overzicht.md).

## Als er iets misgaat

Vind je een fout, dan meld je een [bug](naslag/begrippen.md#bug). Is productie nu geraakt, dan breng je een [hotfix](naslag/begrippen.md#hotfix) uit. Gaat een release mis, dan draai je de wijziging terug.

Lees verder: [Een bug melden](howto/bug-melden.md), [Een hotfix uitbrengen](howto/hotfix.md) en [Een wijziging terugdraaien](git/terugdraaien.md).

## Iets opzoeken

Zoek je een woord, een status of een meting? Kijk dan in de naslag.

Lees verder: [Begrippenlijst](naslag/begrippen.md), [Statussen per werkproces en tracker](naslag/statussen.md) en [Metrieken per werkproces](naslag/metrieken.md).
