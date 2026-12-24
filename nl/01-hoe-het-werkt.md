---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: De weg van een verzoek
---

# De weg van een verzoek naar productie

> **In het kort**
>
> * Elk verzoek volgt dezelfde weg: [backlog-deel](naslag/begrippen.md#backlog-deel), [overdracht](naslag/begrippen.md#overdracht), [ontwikkeldeel](naslag/begrippen.md#ontwikkeldeel), release en leren.
> * De [AI-agent](naslag/begrippen.md#ai-agent) doet het meeste werk. Een mens met naam neemt elk besluit.
> * Een klein [item](naslag/begrippen.md#item) heeft vijf [beslismomenten](naslag/begrippen.md#beslismoment). Het oppakken en de Go (het besluit dat de wijziging live mag, geen programmeertaal) tellen apart.

Op deze pagina volg je één verzoek van het begin tot het eind. Je ziet wat de agent doet en op welk moment een mens beslist. Die weg is in elk [werkproces](naslag/begrippen.md#werkproces) gelijk. Ken je hem, dan herken je hem in elk werkproces terug.

## Eén weg voor elk verzoek

Een verzoek kan een idee zijn, een wens van een klant, een fout of een melding uit productie. Elk verzoek volgt dezelfde weg. Het commando `/flow` (gepland: het bestaat nog niet) leidt het verzoek door acht [fasen](naslag/begrippen.md#fase). Je werkproces bepaalt alleen het ritme en het ontwikkeldeel van het [bord](naslag/begrippen.md#bord).

![Een item van verzoek tot productie, met elf stappen. Op zes zeshoeken beslist een mens.](img/overzicht.svg "Eén item van verzoek tot productie. Elke zeshoek is een besluit van een mens.")

Het diagram toont één item van boven naar beneden. De Product Owner beslist bij het doel en bij de overdracht. De developer keurt het plan goed en opent de pull request. Een reviewer keurt de wijziging goed. De Release Manager geeft de Go.

## Stap voor stap van verzoek tot leren

Nu je de hele weg hebt gezien, volg je het item stap voor stap. Het diagram heeft elf stappen. Hieronder lees je wat er in elke stap gebeurt.

1. **Er komt een verzoek.** De agent noteert het verzoek in de woorden van de [aanvrager](naslag/begrippen.md#aanvrager). Het verzoek komt in het flowbestand `docs/flow/<slug>.md`: een bestand in de repository met het verzoek, de antwoorden en de feiten. De slug is een korte naam van het verzoek, in een paar woorden. Op het bord staat het verzoek in **[Backlog](naslag/begrippen.md#backlog)**.
2. **Het doel.** De agent stelt maximaal vijf vragen over het doel, met een aanbevolen antwoord. De [Product Owner](naslag/begrippen.md#product-owner) antwoordt, of typt `ok` voor alle aanbevolen antwoorden.
3. **De feiten.** De agent leest de code, de documentatie en eerdere besluiten. Elk feit heeft een bron. Wat de agent niet zeker weet, wordt een vraag.
4. **Het item.** De agent schrijft het item met [acceptatiecriteria](naslag/begrippen.md#acceptatiecriterium) en een Behaviour spec. Een Behaviour spec bevat de regels en voorbeelden van het item, in een vaste vorm. Een [verse agent](naslag/begrippen.md#verse-agent) controleert het item. Open vragen gaan in één bericht naar de Product Owner.
5. **De overdracht.** De agent vraagt in een eigen bericht: "Is dit item klaar om te bouwen?" De Product Owner typt `ready <key>`. Met dat woord zegt de Product Owner: dit item is klaar om te bouwen. De key is de vaste code van het item in de [tracker](naslag/begrippen.md#tracker), bijvoorbeeld `SHOP-12`. Het item gaat naar **Ready**.
6. **Oppakken.** Je werkproces bepaalt hoe het team een item oppakt: in een planning, bij het [aanvullen](naslag/begrippen.md#aanvullen) of als er plek is. Lees [Hoe elk werkproces een klaar item oppakt](05-kies-je-werkproces.md#hoe-elk-werkproces-een-klaar-item-oppakt).
7. **Ontwerp en plan.** De agent stelt technische vragen en maakt een plan. De [developer](naslag/begrippen.md#developer) keurt het plan goed. Een item met schermwerk krijgt eerst een UX-ontwerp. Een item met grote technische gevolgen krijgt een technisch ontwerp.
8. **Bouwen.** De agent schrijft eerst een test en dan de code, één regel van het item tegelijk.
9. **Controleren.** De agent draait alle tests en laat een verse agent de code nakijken. De developer leest het verslag en typt `pr <key>`. Een [reviewer](naslag/begrippen.md#reviewer) keurt de [pull request](naslag/begrippen.md#pull-request) goed en voegt hem samen.
10. **De release.** De agent maakt het [releaseverslag](naslag/begrippen.md#releaseverslag). De [Release Manager](naslag/begrippen.md#release-manager) geeft de Go. De [pipeline](naslag/begrippen.md#pipeline) zet de wijziging live en controleert het resultaat.
11. **Leren.** Het team kijkt of de wijziging het doel haalde. Elke bevinding wordt een nieuw item in **Backlog**.

## Hoe de stappen in fasen vallen

In het werk zie je de fasen van het commando `/flow` terug. Het commando noemt de fasen met Engelse namen. De tabel koppelt elke fase aan de stappen hierboven, zodat je ze herkent.

| Fase | Stappen | Waar op het bord |
|---|---|---|
| [Intake](naslag/begrippen.md#intake) | 1 en 2: het verzoek en het doel | Backlog |
| Know | 3: de feiten | [Refining](naslag/begrippen.md#refining) |
| Story | 4 en 5: het item en de overdracht | Refining, daarna Ready |
| Design | 7: ontwerp en plan | Ontwikkeldeel |
| Build | 8: bouwen | Ontwikkeldeel |
| Verify | 9: controleren | Ontwikkeldeel |
| Release | 10: de release | Ontwikkeldeel |
| Learn | 11: leren | Na de release |

Stap 6, het oppakken, hoort bij geen fase. Elk werkproces doet die stap op zijn eigen manier.

## De beslismomenten van een klein item

![Een persoon legt een zeshoekig teken op één van drie kaarten die agents klaarlegden.](illustraties/03HumanDecides.png)

In de stappen zag je al waar een mens beslist. Hier zie je die momenten bij elkaar. Een agent bereidt elk besluit voor. Een persoon met naam neemt het besluit. Die persoon ziet een korte samenvatting en antwoordt met één woord. De woorden staan in [Beslissingswoorden](naslag/beslissingswoorden.md).

Voor één klein item beslist een mens op deze vijf momenten:

| Moment | Wie beslist | Woord |
|---|---|---|
| Doel en [route](naslag/begrippen.md#route) van het verzoek | Product Owner | `ok` of de antwoorden |
| Het item is klaar om te bouwen | Product Owner | `ready <key>` |
| Het plan van de agent | Developer | `ok` |
| Het verslag van de bouw | Developer | `pr <key>` |
| De wijziging in de pull request | Reviewer | goedkeuren in de pull request |

Twee momenten tellen apart, want ze gelden voor een groep items: de planning of het aanvullen, en de Go. Een vraag van de agent tijdens het werk is een extra moment. Werk je alleen, dan vervangt een check met een verse agent de review van een andere persoon. Dan beslis je vier keer per item. Een kaart gaat nooit vanzelf naar de volgende [kolom](naslag/begrippen.md#kolom). Een check (zie [Harde en zachte checks](#harde-en-zachte-checks)) controleert of een mens het besluit echt nam.

<details>
<summary>Wat een agent nooit doet</summary>

- Een agent voegt nooit zelf een pull request samen.
- Een agent keurt nooit zelf goed.
- Een agent zet nooit zelf iets in productie en draait nooit zelf terug.
- Een agent schrijft nooit "Approved:" of "Go:" uit eigen woorden. De agent kopieert de regel uit het besluit van de persoon.
- Als niemand antwoordt, gebeurt er niets. Na één werkdag staat het item in het [bordoverzicht](naslag/begrippen.md#bordoverzicht) onder "wacht op een persoon".

</details>

## Waar vind je welke informatie?

Wil je later iets terugzoeken, dan helpt het om te weten waar het staat. De tabel geeft per soort informatie de plaats.

| Informatie | Plaats |
|---|---|
| Het verzoek, de antwoorden over het doel, de feiten en de stappen | Het flowbestand `docs/flow/<slug>.md` in de repository |
| Het item met de criteria en de Behaviour spec | Een item in de tracker, of `docs/backlog/<key>.md` zonder tracker |
| De kolom op het bord | Het statusveld van de tracker, of de regel `**Board:**` in het itembestand |
| Of het item klaar is | Het [label](naslag/begrippen.md#label) `spec:draft` of `spec:ready` |
| Een besluit van een persoon | Een reactie op het item, en een regel in het [logboek van besluiten](naslag/begrippen.md#logboek-van-besluiten) `.work-process/decisions.jsonl` |
| De keuzes van het project | `.claude/process.json` en `.claude/rules/delivery.md` |

## Harde en zachte checks

Een besluit moet er echt zijn voordat het werk verder gaat. Daarvoor zorgen checks. Er zijn twee soorten.

Een **harde check** houdt een stap tegen. Een voorbeeld: de git-server weigert een merge zonder goedkeuring van een andere persoon. Een **zachte check** meldt het probleem, maar iemand kan eromheen. Een voorbeeld: een regel in het logboek van besluiten. Je kiest de checks in de [wizard](naslag/begrippen.md#wizard). Lees [Harde checks aanzetten](howto/harde-checks-aanzetten.md).

## Wat er gebeurt als de controle na de release faalt

Soms gaat een release toch mis. Dan wil je weten wie wat doet. Na een rode controle draait de pipeline of een persoon productie terug ([rollback](naslag/begrippen.md#rollback)). Een agent doet dat nooit. Het item krijgt geen status [Done](naslag/begrippen.md#done) en houdt de [vlag](naslag/begrippen.md#vlag) "rolled back". Daarna kiest het team één van twee wegen:

| Weg | Wat er gebeurt | Wie | Kolom van het item |
|---|---|---|---|
| Vooruit repareren | Een nieuw, gekoppeld [bug-item](naslag/begrippen.md#bug) lost de oorzaak op. De volgende Go neemt het item en de oplossing samen mee. | Het team, via de gewone weg | Blijft staan met de vlag "rolled back" |
| Terugdraaien met een [revert](naslag/begrippen.md#revert) | Een nieuwe pull request haalt de wijziging uit [main](naslag/begrippen.md#main) | Een persoon, met een eigen review | **[Removed](naslag/begrippen.md#removed)**. Het werk komt terug als een nieuw item. |

Lees [Een wijziging terugdraaien](git/terugdraaien.md).

## Lees verder

Je kent nu de hele weg. Op de volgende pagina's lees je meer over elk deel.

- [Het backlog-deel](02-de-backlog.md)
- [De overdracht](03-de-overdracht.md)
- [Een werkproces kiezen](05-kies-je-werkproces.md)
