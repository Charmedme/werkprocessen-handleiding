---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een hotfix uitbrengen
---

# Een hotfix uitbrengen

> **In het kort**
>
> * Wie: de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) (de persoon die bij een incident beslist), met een [developer](../naslag/begrippen.md#developer), een [reviewer](../naslag/begrippen.md#reviewer) en de [Release Manager](../naslag/begrippen.md#release-manager).
> * Wanneer: als productie nu geraakt is.
> * Wat je nodig hebt: een melding van een gebruiker, via de servicedesk of een andere persoon. Productie is nu geraakt.
> * Resultaat: de fix staat live en op [main](../naslag/begrippen.md#main). De [Product Owner](../naslag/begrippen.md#product-owner) weet ervan.

Is productie nu geraakt, dan wil je snel herstellen, zonder de controles over te slaan. Op deze pagina lees je wie wat doet, van de melding tot de fix in productie. Je leest ook hoe dat gaat in het [autonome proces](../werkprocessen/autonoom.md).

Een hotfix herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal [item](../naslag/begrippen.md#item) naar de [backlog](../naslag/begrippen.md#backlog). Dat geldt in elk werkproces.

De incident-eigenaar is de persoon die bij een incident beslist. In Scrum met AI is dat de [Release Manager](../naslag/begrippen.md#release-manager), en in Standaard Agile standaard ook. In [Kanban](../naslag/begrippen.md#kanban) en Scrumban is het de persoon met de rol [SRE](../naslag/begrippen.md#sre) / Operations. De [wizard](../naslag/begrippen.md#wizard) (het commando `/setup`) vraagt ook een vaste vervanger.

![Een hotfix van melding tot live. Op vier zeshoeken beslist een mens. Stap 6 geldt alleen als main werk zonder Go bevat.](../img/hotfix.svg "Een hotfix slaat het backlog-deel over. De incident-eigenaar beslist, en de review en de Go blijven.")

Het diagram toont de hotfix van boven naar beneden. Een gebruiker meldt een fout en de incident-eigenaar zegt expedite. De agent schrijft het item en bouwt de fix. Een developer opent de pull request. Een reviewer keurt hem goed en voegt samen in main.

Daarna volgt een van twee routes. Staat er op main geen ander werk dat nog wacht op de Go? Dan volg je route A: de fix gaat vanaf main live. Staat er wel zulk werk op main? Dan volg je route B: er gaat ook een kopie naar een [releasebranch](../naslag/begrippen.md#releasebranch) (stap 9 en 10).

In beide routes geeft de Release Manager de Go. De Go is het besluit dat een wijziging live mag. Go is hier geen programmeertaal.

Eén regel moet je kennen voordat je begint:

> **Let op**
>
> Er loopt maximaal één hotfix tegelijk. Een tweede hotfix mag alleen met `expedite <key> over <eerste key>`. Met [expedite](../naslag/begrippen.md#expedite) geeft de incident-eigenaar een hotfix voorrang.

## De stappen in drie regels

Eerst de stappen in het kort. Daarna lees je wat elke persoon doet en ziet.

1. De incident-eigenaar zegt `expedite <key>`.
2. De [agent](../naslag/begrippen.md#ai-agent) bouwt de fix vanaf main, op een eigen branch. Een test controleert de ene regel van het gewenste gedrag die kapot is.
3. De review en de Go blijven zoals altijd.

## Stap voor stap

1. Lees de melding van de gebruiker. De servicedesk of een andere persoon gaf die aan je door.
2. Als incident-eigenaar typ je `expedite <key>`.

   Wat je ziet: het item gaat direct van **Backlog** naar de eerste bouwkolom van je werkproces. Het mag de [kolomlimiet](../naslag/begrippen.md#kolomlimiet) passeren.
3. Optioneel: typ `rollback <key>` om de schade eerst te beperken. Een [rollback](../naslag/begrippen.md#rollback) zet productie terug op de vorige versie.

   Wat je ziet: de [pipeline](../naslag/begrippen.md#pipeline) of een persoon rolt productie terug, nooit de agent.
4. De agent schrijft het hotfix-item. Daarin staan de ene regel van het gedrag die kapot is, wat er nu gebeurt en wat er moet gebeuren.

   Wat je ziet: het item met deze drie delen, en de regel "herstelt bestaand gedrag".
5. De agent bouwt de fix met een test voor die regel, op een eigen branch vanaf main.

   Wat je ziet: een verslag van de agent. De test van de regel is groen.
6. Als developer lees je het verslag en typ je het [beslissingswoord](../naslag/begrippen.md#beslissingswoord) `pr <key>`. De [key](../naslag/begrippen.md#key) is de vaste code van het item.

   Wat je ziet: een pull request met de fix. De checks lopen.
7. Als reviewer keur je de pull request goed. Bevat hij iets nieuws, keur dan niet goed.

   Wat je ziet: de goedkeuring op de git-server.
8. Als reviewer voeg je de pull request samen met [squash](../naslag/begrippen.md#squash) in main: alle commits van de branch worden één commit.

   Wat je ziet: één nieuwe commit op main.
9. Kijk of er op main ook ander werk staat dat nog wacht op de Go. Let op: samengevoegd is nog niet live. Werk op main gaat pas live na een Go.

   Op het bord zie je dat in de kolom met samengevoegd werk zonder Go. Dat is **Ready to release** in Kanban, **Done** in Scrum met AI, **Release** in Scrumban en **Merged** in Standaard Agile. Staat daar alleen je hotfix, of is de kolom leeg? Dan wacht er geen ander werk.

   In git vergelijk je main met de [tag](../naslag/begrippen.md#tag) die nu in productie staat. Het commando `git log <tag in productie>..main` toont de commits op main die nog niet live zijn. Zie je meer dan de commit van je fix, dan wacht er ander werk. Lees ook de tabel in [Twee routes voor een hotfix](../git/bug-en-hotfix.md#twee-routes-voor-een-hotfix).

   Wacht er ander werk? Maak dan als incident-eigenaar een releasebranch `release/<tag in productie>` vanaf de tag die nu in productie staat. Wacht er geen ander werk? Ga dan naar stap 11.

   Wat je ziet: de nieuwe branch op de git-server.
10. De agent kopieert de fix van main naar die releasebranch met `cherry-pick -x`, in een tweede pull request. Een cherry-pick kopieert een commit naar een andere branch. De optie `-x` zet in de kopie een verwijzing naar het origineel. De reviewer van de eerste pull request keurt goed en voegt samen.

    Wat je ziet: de fix op de releasebranch, met een verwijzing naar de commit op main.
11. Als Release Manager typ je `go <key>`. Dat is de Go.

    Wat je ziet: de pipeline zet de fix live en controleert het resultaat. Na stap 9 en 10 komt de release van de releasebranch.
12. Vertel het de Product Owner. Veranderde de fix een regel, dan krijgt de Product Owner daar een vraag over.

    Wat je ziet: een reactie op het item voor de Product Owner.

De fix gaat altijd eerst naar main, nooit alleen naar de releasebranch. Ook een releasebranch kan dezelfde serverregels krijgen als main: lees [Twee afspraken voor elke repository](../git/overzicht.md#twee-afspraken-voor-elke-repository).

Lees ook [Wat je abonnement moet kunnen](harde-checks-aanzetten.md#wat-je-abonnement-moet-kunnen) en [Bug en hotfix per werkproces](../git/bug-en-hotfix.md).

Is de fix live? Dan controleer je het resultaat.

## Controleren of het werkt

- De [controle na de release](../naslag/begrippen.md#controle-na-de-release) is groen.
- Het item staat op **[Done](../naslag/begrippen.md#done)** (in Scrum met AI: **[Released](../naslag/begrippen.md#released)**).
- Er is een [postmortem](../naslag/begrippen.md#postmortem): een verslag na het incident, met de acties als nieuwe items. In Scrumban is die er binnen 5 werkdagen.

## Terugdraaien

Is de controle na de release rood, dan rolt de pipeline of de Release Manager terug. Met `rollback <key> revert` haalt een nieuwe pull request de wijziging weer uit main. Een nieuw bug-item lost de oorzaak op. Lees [Een wijziging terugdraaien](../git/terugdraaien.md).

## Hotfix in het autonome proces

Werkt je team met het autonome proces? Dan gaat een hotfix anders. Eén repository heeft één werkproces. In een autonome repository volgt een hotfix de regels van dat werkproces. De agent begint direct, ook zonder toezicht. Er zijn twee checks van mensen.

De Release Manager doet beide checks. Dat kan elke persoon zijn, bijvoorbeeld een engineer.

![Een hotfix in het autonome proces. Twee zeshoeken: check 1: de Release Manager keurt het onderzoek goed. Check 2: de Release Manager geeft de Go op de commit.](../img/autonoom-hotfix.svg "In het autonome proces begint de agent direct. De Release Manager keurt het onderzoek goed en geeft de Go.")

Het diagram toont de stappen van boven naar beneden. Een stippellijn gaat terug naar het onderzoek als check 1 een nieuw onderzoek vraagt.

1. Een gebruiker meldt een fout. De servicedesk of een andere persoon maakt de hotfix-taak. De wizard noemt wie dat mag.
2. De agent maakt een eigen branch vanaf main. Main is hier gelijk aan productie, want main bevat alleen versies met een Go.
3. De agent onderzoekt de oorzaak, de impact en de omvang van de fix. Hij zet dat in een pull request, met een test van de kapotte regel. Die test faalt nog.

   Wat je ziet: een pull request die nog niet samengevoegd kan worden. De test van de regel is rood.
4. [Check 1](../naslag/begrippen.md#check-1): de Release Manager controleert het onderzoek en keurt de pull request goed op de git-server. Of de Release Manager vraagt een nieuw onderzoek, maximaal twee rondes. Vraagt de fix iets nieuws, dan wijst de Release Manager de hotfix af. Er komt dan een normaal verzoek in de backlog.

   Wat je ziet: de goedkeuring op de pull request. Pas dan bouwt de agent de fix.
5. De agent bouwt de fix in dezelfde pull request. Een nieuwe commit maakt de goedkeuring van check 1 ongeldig. De checks moeten groen zijn. Een script controleert dat de fix alleen de bestanden en mappen raakt die check 1 goedkeurde.
6. Check 2: de Release Manager leest de wijziging en geeft de Go op precies die commit. De hotfix staat vooraan in de rij voor de Go.

   Wat je ziet: de pipeline voegt samen in main, zet de fix live en zet een tag.

Het [bot-account](../naslag/begrippen.md#bot-account) van de agent pusht elke commit, ook bij een hotfix. Een persoon pusht nooit naar de branch. Zo is de Release Manager bij check 1 en bij de Go nooit de maker. Dat geldt ook als je alleen werkt.

Een releasebranch is hier niet nodig. Main bevat nooit werk zonder Go.

### Wie keurt het onderzoek goed?

De Release Manager. Dat is dezelfde rol die later de Go geeft. Het kan elke persoon zijn, bijvoorbeeld een engineer. De Release Manager volgt het werk van de agent. Deze persoon controleert het onderzoek: de oorzaak, de impact en de omvang van de fix.

De agent pusht met zijn eigen bot-account. Zo is de Release Manager nooit de maker van de commits die deze goedkeurt.

Lees [Autonoom](../werkprocessen/autonoom.md#bug-en-hotfix-in-autonoom).

Bron: het ontwerp van de werkprocessen (20 december 2026). Ook een aantal besluiten van de eigenaar van de werkprocessen.
