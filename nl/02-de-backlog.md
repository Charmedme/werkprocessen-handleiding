---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Het backlog-deel
---

# Het backlog-deel: van verzoek tot klaar item

![Een los idee wordt via vragen en verfijnen een klein, klaar werkitem.](illustraties/04Backlog.png)

> **In het kort**
>
> * Het [backlog-deel](naslag/begrippen.md#backlog-deel) maakt van een verzoek een klein [item](naslag/begrippen.md#item) dat klaar is om te bouwen.
> * De stappen zijn in elk [werkproces](naslag/begrippen.md#werkproces) gelijk. Alleen vier getallen (limieten voor [Refining](naslag/begrippen.md#refining) en Ready, onderaan deze pagina) en het aantal mensen verschillen.
> * De [Product Owner](naslag/begrippen.md#product-owner) beslist twee keer: bij het doel en bij `ready`. Met het woord `ready` zegt de Product Owner: dit item is klaar om te bouwen. Een open vraag is een extra moment.

Een team kan alleen goed bouwen als het item klein en duidelijk is. Op deze pagina zie je hoe de agent een los verzoek omzet in zo'n item. Je leest ook waar de Product Owner beslist, en waar je alles terugvindt.

## De zeven stappen van verzoek tot klaar item

Eerst zie je de hele weg in één diagram. Daarna lees je wat er in elke stap gebeurt.

![Zeven stappen van verzoek tot klaar item. Op drie zeshoeken beslist de Product Owner.](img/backlog-stappen.svg "Het backlog-deel in zeven stappen. De Product Owner beslist bij het doel, bij open vragen en bij ready.")

De agent doet vier stappen en de Product Owner beslist drie keer. De zeshoek met een stippellijn is er alleen als er een vraag open is. Bij "Wijzigen" gaat het item terug naar het verfijnen.

1. **Het verzoek noteren.** De agent schrijft het verzoek op in de woorden van de [aanvrager](naslag/begrippen.md#aanvrager). De agent zoekt naar dubbele items en stelt een type en een route voor. De route is de weg die het verzoek volgt: [story](naslag/begrippen.md#story), [bug](naslag/begrippen.md#bug), [klus](naslag/begrippen.md#klus), [spike](naslag/begrippen.md#spike), [feature](naslag/begrippen.md#feature) of [epic](naslag/begrippen.md#epic). Het verzoek staat in het [flowbestand](naslag/begrippen.md#flowbestand) `docs/flow/<slug>.md`, met de regel `**Board:** backlog`.
2. **Doel en route bevestigen.** De agent stelt maximaal vijf vragen: waarom, voor wie, hoe meet je succes en wat valt erbuiten. Elke vraag heeft een aanbevolen antwoord. De Product Owner antwoordt, typt `ok` voor de aanbevolen antwoorden of `skip` om de vragen over te slaan. Het item gaat naar **Refining**.
3. **De feiten opzoeken.** De agent leest de code, de documentatie en eerdere besluiten van het deel dat het doel raakt. Elk feit krijgt een bestand of een link als bron. Een feit zonder bron wordt een vraag.
4. **Het item schrijven.** De agent schrijft het item met de [skill](naslag/begrippen.md#skill) van het type. Een story of bug krijgt [acceptatiecriteria](naslag/begrippen.md#acceptatiecriterium) en een Behaviour spec: de regels en voorbeelden in een vaste vorm. Een klus (chore) krijgt een tabel met checks. Een spike krijgt een vraag, een tijdslimiet en een besluitregel.
5. **Het item [verfijnen](naslag/begrippen.md#verfijnen).** Een [verse agent](naslag/begrippen.md#verse-agent) controleert het item vanuit [drie blikken](naslag/begrippen.md#drie-blikken): product, ontwikkeling en test. Een item heeft maximaal 8 acceptatiecriteria en 7 regels in de Behaviour spec. De Product Owner splitst een groter item.
6. **Open vragen beantwoorden.** Alleen als er een vraag open is. De agent stuurt alle productvragen in één bericht, met een aanbevolen antwoord. De Product Owner antwoordt in één keer. Het verfijnen duurt maximaal drie rondes.
7. **Ready zeggen.** De agent toont de tekst van het item en de uitslag van de [ready-check](naslag/begrippen.md#ready-check). De agent vraagt in een eigen bericht: "Is dit item klaar om te bouwen?" De Product Owner typt `ready <key>`. Lees [De overdracht](03-de-overdracht.md).

> **Tip**
>
> Een klein item kan in één zitting door alle stappen. Je maakt het item dan eerst in de [sessie](naslag/begrippen.md#sessie). Pas na `ready` komt het in de [tracker](naslag/begrippen.md#tracker), meteen in de [kolom](naslag/begrippen.md#kolom) Ready.

## Drie blikken op één item

In stap 5 verfijnt een verse agent het item. Dat is het moment om gaten te vinden, nog voordat iemand bouwt. Bij het verfijnen kijkt het team vanuit drie blikken naar het item. Elke blik stelt een eigen vraag en vindt een eigen soort gat.

| Blik | Vraag | Wat deze blik controleert | Wie kijkt standaard |
|---|---|---|---|
| Productblik | Welk probleem lossen we op? | Het doel, de gebruiker, de regels en de grenzen | De agent, in de rol van [Business Analyst](rollen/business-analyst.md) |
| Ontwikkelblik | Hoe kunnen we het bouwen? | Een botsing met een technisch feit, en of het item te groot is | Een verse agent |
| Testblik | Wat kan er misgaan? | Een voorbeeld net onder, precies op en net boven elke grens, en woorden met twee betekenissen. Bij een leeftijdsgrens van 18 zijn dat 17, 18 en 19. | Een verse agent |

Een technische vraag hoort hier niet. Die komt na de [overdracht](naslag/begrippen.md#overdracht), bij het plan. Werk je met een Product Owner en een Business Analyst, dan kun je in de [wizard](naslag/begrippen.md#wizard) kiezen dat mensen meelezen. Een [developer](naslag/begrippen.md#developer) en een tester met naam lezen dan het concept. Zij antwoorden binnen één werkdag. Hun antwoord is advies, geen [beslismoment](naslag/begrippen.md#beslismoment).

De drie vragen komen uit de woordenlijst van de Agile Alliance.

## De drie kolommen op het bord

Terwijl het item door de stappen gaat, schuift de kaart over het [bord](naslag/begrippen.md#bord). In het backlog-deel zijn dat drie kolommen.

![Het backlog-deel van het bord: Backlog, Refining en Ready, met de overdracht tussen Refining en Ready.](img/backlog-bord.svg "Het backlog-deel van het bord. De kolommen zijn in elk werkproces gelijk, de limieten niet.")

De tekening toont het backlog-deel van het ene bord van je team, met een voorbeeldkaart per kolom. De limieten in de tekening zijn die van Kanban. Tussen Refining en Ready ligt de overdracht. Na Ready volgen de kolommen van het ontwikkeldeel. Die verschillen per werkproces.

| Kolom | Betekenis | Eigenaar |
|---|---|---|
| **[Backlog](naslag/begrippen.md#backlog)** | Het item is een verzoek waar nu niemand aan werkt. Weghalen kost niets. | Product Owner |
| **Refining** | Het item krijgt feiten, tekst en antwoorden. De agent doet het werk. | Product Owner |
| **Ready** | Het item is goedgekeurd. Niemand is ermee begonnen. | Product Owner |

Niet op het bord: **[Removed](naslag/begrippen.md#removed)**, voor een item dat niet nodig, dubbel of gesplitst is. Removed is een uitgang, geen kolom.

## Werk je alleen of met een Business Analyst?

Misschien doe je alles zelf. Of je team heeft een Product Owner en een Business Analyst. De stappen zijn altijd gelijk. Je kiest in de wizard alleen wie het werk doet.

| Onderdeel | Eén persoon | Een Product Owner met een Business Analyst |
|---|---|---|
| Wie brengt het verzoek | Jij zelf | Iedereen: een gebruiker, een collega of een melding |
| Wie werkt aan het item | Jij, met de agent als Business Analyst | De Business Analyst, met de agent |
| Wie beslist | Jij, in de rol van Product Owner | De Product Owner (de Business Analyst bereidt voor) |
| Waar de Product Owner antwoordt | In de sessie | In de eigen sessie, of met een reactie in de tracker |
| Beslismomenten per klein item | 2, en 1 extra bij een open vraag | 2, en 1 extra bij een open vraag |

De wizard bewaart de keuze in `.claude/process.json`, onder `backlog.mode`. De waarde is `one` (één persoon doet alles) of `po-ba` (een Product Owner met een Business Analyst).

## Een item parkeren, splitsen of weghalen

Niet elk item gaat meteen naar Ready. De Product Owner kan een item altijd parkeren, splitsen of weghalen. De woorden staan in [De overdracht](03-de-overdracht.md#wat-de-product-owner-ziet-en-beslist).

## Waar vind je welke informatie?

Zoek je later iets terug, dan zie je hier waar het staat en wie het schrijft.

| Informatie | Plaats | Wie schrijft het |
|---|---|---|
| Het verzoek, de antwoorden over het doel en de feiten | `docs/flow/<slug>.md` | De agent |
| Het doel, de besluiten en de verhaalkaart van groter werk. Een verhaalkaart toont hoe de stories samen het doel halen. | `docs/backlog/<slug>/intent.md` | De agent |
| Het item | De tracker, of `docs/backlog/<key>.md` | De agent, na het ja van de Product Owner |
| Of het item klaar is | Het [label](naslag/begrippen.md#label) `spec:draft` of `spec:ready` | Alleen de verfijnstap |
| De kolom op het bord | Het statusveld, of de regel `**Board:**` | Alleen de [verplaatsstap](naslag/begrippen.md#verplaatsstap) (gepland) |
| De volgorde | Het volgordeveld, of `docs/backlog/order.md` | De Product Owner |
| De open vragen | Eén reactie op het item | De agent, nadat de persoon de tekst goedkeurde |
| Een besluit | Een reactie op het item met naam, datum en reden | De verplaatsstap (gepland) |

De verplaatsstap is het deel van de [plugin](naslag/begrippen.md#plugin) dat een item na een besluit naar de volgende kolom zet.

<details>
<summary>De vier getallen die je werkproces kiest</summary>

Elk werkproces kiest vier getallen voor het backlog-deel. Het zijn startwaarden. Het team stelt ze bij in de eerste review.

| Getal | Kanban | Scrum met AI | Scrumban | Standaard Agile | Autonoom |
|---|---|---|---|---|---|
| [Kolomlimiet](naslag/begrippen.md#kolomlimiet) van Refining | 3 items | 5 items | 3 items | 3 items | 3 items |
| Verfijnstop: maximum in Ready | 3 items | geen | 3 items | geen | 6 items |
| [Bestelpunt](naslag/begrippen.md#bestelpunt): de Product Owner vult aan | geen | geen | 1 item | geen | geen |
| Te oud in Ready: terug naar Refining | geen | geen | geen | geen | na 14 werkdagen |

De verfijnstop is geen kolomlimiet. Vanaf dit aantal items in Ready start er geen nieuw verfijnwerk. Een goedgekeurd item komt altijd in Ready, ook boven de verfijnstop.

</details>
