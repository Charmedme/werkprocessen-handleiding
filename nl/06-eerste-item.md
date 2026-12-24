---
type: les
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Je eerste item
---

# Je eerste item, van idee tot live

> **In het kort**
>
> * In deze les breng je alleen één klein [item](naslag/begrippen.md#item) van idee naar productie.
> * Je werkt met [Kanban](naslag/begrippen.md#kanban) en GitHub. De agent doet het werk, jij beslist zes keer.
> * Daarna ken je elke stap van het [werkproces](naslag/begrippen.md#werkproces), en weet je welke commando's nu al werken.

Een werkproces leer je het snelst door het één keer zelf te doen. In deze les neem je één klein item mee, van het eerste idee tot de wijziging in productie. Bij elke stap zie je wat je typt en wat je daarna ziet.

Deze les toont het geplande gedrag: een stap met "(gepland)" werkt nog niet, een regel "Vandaag:" werkt nu al.

## Wat je nodig hebt

Zorg eerst dat je dit klaar hebt staan:

- [Claude Code](naslag/begrippen.md#claude-code) in een git-repository op GitHub, met de GitHub-opdrachtregel `gh` ingelogd
- beheerrechten op de repository
- een GitHub-project: het bord van GitHub, met het veld Status
- de [plugins](naslag/begrippen.md#plugin) dev-setup, dev-flow en product-flow
- een [pipeline](naslag/begrippen.md#pipeline) die je app uitrolt, met een [controle na de release](naslag/begrippen.md#controle-na-de-release)

Claude Code is het programma waarin je met de AI-agent werkt, in de terminal of in je editor. Een plugin is een uitbreiding van Claude Code: hij voegt commando's en skills toe. Het commando `/setup` komt uit de plugin dev-setup.

De plugin work-process is gepland. Hij staat nog niet in de marketplace, en je kunt hem nog niet installeren. De stappen met "(gepland)" hebben die plugin nodig.

Zo installeer je de plugins. Voeg in de terminal eerst één keer de marketplace toe: de lijst met plugins.

```sh
claude plugin marketplace add Charmedme/maikelsoft-skills
```

Installeer daarna elke plugin:

```sh
claude plugin install dev-setup@maikelsoft-skills
claude plugin install dev-flow@maikelsoft-skills
claude plugin install product-flow@maikelsoft-skills
```

Oefen het liefst in een testrepository. Het voorbeeld is een webwinkel met een lijst van bestellingen.

## Wat vandaag al werkt

Een deel van de stappen is nog gepland. De tabel toont per stap wat je vandaag al kunt gebruiken. De Go in de tabel is jouw besluit dat de wijziging naar productie mag. Go is hier geen programmeertaal.

| Stap | Gepland | Vandaag |
|---|---|---|
| Project inrichten | Het scherm van het werkproces in `/setup` | `/setup` richt de werkwijze en de checks van de bestaande plugins in |
| Verzoek en [story](naslag/begrippen.md#story) | `/flow` start vanzelf | `/product-flow:to-backlog` of `/product-flow:user-story` schrijft de story met criteria en [Behaviour spec](naslag/begrippen.md#behaviour-spec) |
| Ready | Het woord `ready <key>` (jij zegt: dit item is klaar om te bouwen) en de [overdracht](naslag/begrippen.md#overdracht) | De [verfijnstap](naslag/begrippen.md#verfijnen) vraagt "Is this item ready to build?". Na je ja zet `/product-flow:backlog-push` het item in GitHub. |
| Bouwen | `/flow <key>` | `/dev-flow:build <key>` bouwt het item test-first tot geteste [commits](naslag/begrippen.md#commit) |
| [Pull request](naslag/begrippen.md#pull-request), Go, leren | De woorden `pr`, `go` en de stap Learn | Je opent de pull request en rolt uit zoals je project dat nu doet |

## Het project inrichten (deels gepland)

Je begint met het inrichten van je project. Dat doe je één keer.

1. Typ `/setup` in Claude Code.

   Wat je ziet: een scherm met de feiten die de [wizard](naslag/begrippen.md#wizard) vond, met waar hij ze vond. Bijvoorbeeld GitHub, jouw beheerrecht en 1 auteur in git.
2. Typ `express`. Daarmee neem je alle aanbevolen keuzes in één keer over.

   Wat je ziet: één scherm met de aanbevolen keuzes: Kanban, de standaardwerkwijze en de checks van Kanban.
3. Typ `ok`.

   Wat je ziet: de lijst met alle bestanden die de wizard schrijft, en de [serverinstellingen](naslag/begrippen.md#serverinstelling) voor GitHub.
4. Lees de lijst en typ `ok`.
5. Typ `verify` als de wizard daarom vraagt.

   Wat je ziet: per check VERIFIED LIVE, SCRIPT TESTED of NOT VERIFIED. VERIFIED LIVE betekent: de check is in deze [sessie](naslag/begrippen.md#sessie) echt getest. Claude Code of de server weigerde een echte poging, of de wizard las de instelling terug. SCRIPT TESTED betekent: alleen het script draaide, op testinvoer. NOT VERIFIED betekent: er is geen bewijs.

Als een check NOT VERIFIED is, lees dan de reden in het verslag. Je kunt de les toch volgen.

## Een verzoek geven (gepland)

Je project is klaar. Nu geef je de agent je eerste verzoek.

1. Typ je verzoek in gewone woorden: `Voeg een CSV-export toe aan de lijst van bestellingen`.

   Wat je ziet: de agent start `/flow`. Je krijgt één bericht met de [route](naslag/begrippen.md#route) (story) en maximaal vijf vragen over het doel. Elke vraag heeft een aanbevolen antwoord.
2. Typ `ok` om alle aanbevolen antwoorden te nemen. Of typ je eigen antwoorden.

   Wat je ziet: de agent zoekt de feiten in de code. Daarna schrijft de agent de story met [acceptatiecriteria](naslag/begrippen.md#acceptatiecriterium) en een Behaviour spec.

Vandaag: typ `/product-flow:user-story` met je verzoek. Je krijgt dezelfde story met criteria en Behaviour spec.

## Optioneel: de open vragen beantwoorden

Deze stap is er alleen als er een vraag open is.

1. Lees het bericht met de open vragen. Elke vraag heeft opties en een aanbevolen antwoord.
2. Typ je antwoorden in één bericht, of `ok`.

   Wat je ziet: de agent past de story aan.

## Ready zeggen (gepland)

De story is af. Nu beslis je of het item klaar is om te bouwen.

1. Lees het bericht met de vraag "Is dit item klaar om te bouwen?". Je ziet de tekst van de story, de uitslag van de [ready-check](naslag/begrippen.md#ready-check) en wat de agent in GitHub zet.
2. Typ `ready <key>`, met de [key](naslag/begrippen.md#key) uit het bericht.

   Wat je ziet: een nieuw issue in GitHub. In je GitHub-project staat het veld Status op **Ready**. Op het issue staat de reactie "Ready for development".

Als de ready-check een fout toont, typ dan `change` met wat er anders moet.

Vandaag: de verfijnstap vraagt "Is this item ready to build?". Typ `yes`. Daarna zet `/product-flow:backlog-push` het issue in GitHub na je ja.

## Het item in Next zetten (gepland)

Het item staat in Ready. Nu beloof je het werk, door het item in [Next](naslag/begrippen.md#next) te zetten.

1. Start een nieuwe sessie, of lees het [bordoverzicht](naslag/begrippen.md#bordoverzicht) aan het begin van de sessie.

   Wat je ziet: het overzicht met je item in **Ready** en de vrije plekken in **Next**.
2. Typ `commit <key>`. Dit is een [beslissingswoord](naslag/begrippen.md#beslissingswoord), geen git-commit: je zet het item in Next en belooft het werk.

   Wat je ziet: het item staat in **Next**. Vanaf nu telt de [doorlooptijd](naslag/begrippen.md#doorlooptijd).

## Het item starten en het plan goedkeuren (gepland)

Nu gaat de agent bouwen. Eerst keur je het plan goed.

1. Typ `/flow <key>`.

   Wat je ziet: het item gaat naar **In progress**. De agent stelt technische vragen en toont een plan.
2. Lees het plan en typ `ok`.

   Wat je ziet: de agent bouwt. Eerst een test, dan de code, één regel van de story tegelijk.

Vandaag: typ `/dev-flow:build <key>`. De agent bouwt het item test-first tot geteste commits.

## De pull request openen (gepland)

De agent is klaar met bouwen. Nu lees je het resultaat en open je de pull request.

1. Lees het [eindverslag](naslag/begrippen.md#eindverslag) van de agent: de tests, de [verborgen tests](naslag/begrippen.md#verborgen-tests) en de review van een [verse agent](naslag/begrippen.md#verse-agent).
2. Typ `pr <key>`.

   Wat je ziet: de agent pusht de [branch](naslag/begrippen.md#branch) en opent de pull request. Het item gaat naar **In review**. De checks in GitHub starten.

Als een check rood is, leest de agent het log en repareert de fout. De agent pusht nooit met force.

Vandaag: na `/dev-flow:build` push je de branch en open je de pull request zelf. Werk een branch met een open pull request bij met een merge van [main](naslag/begrippen.md#main), niet met een [rebase](naslag/begrippen.md#rebase). Lees [Een branch bijwerken](git/branch-bijwerken.md).

## De pull request samenvoegen (gepland)

Je werkt alleen. Daarom vervangt de check "agent-review" de review van een andere persoon. Die check is gepland. Dat is een zwakkere check dan een tweede persoon. Jouw Go in het volgende deel is de check van een mens.

1. Wacht tot alle checks groen zijn, ook "agent-review".
2. Lees de bevindingen van de review in de pull request.
3. Klik in GitHub op de knop om samen te voegen.

   Wat je ziet: het item staat in **Ready to release**. De standaard is samenvoegen met [squash](naslag/begrippen.md#squash): één commit per item op main. Lees [Een integratiemethode kiezen](git/integratiemethode.md).

## De Go geven (gepland)

Het item is samengevoegd. Nu beslis je of de wijziging live gaat.

1. Lees het [releaseverslag](naslag/begrippen.md#releaseverslag): de items, de notities, de stappen om terug te draaien en de controle na de release.
2. Typ `go <key>`.

   Wat je ziet: de pipeline zet de wijziging live en draait de controle. Bij groen staat het item op **[Done](naslag/begrippen.md#done)** en is het issue gesloten.

Als de controle rood is, rolt de pipeline terug. Typ dan `rollback <key>` of `rollback <key> revert`. Met `revert` haalt een nieuwe pull request de wijziging weer uit main. Een nieuw [bug-item](naslag/begrippen.md#bug) lost de oorzaak op. Lees [Een wijziging terugdraaien](git/terugdraaien.md).

## Leren van het resultaat (gepland)

De wijziging is live. Nu kijk je wat ze opleverde.

1. Lees de meting die de agent na de release verzamelt.
2. Kies welke bevinding een nieuw item wordt.

   Wat je ziet: elke gekozen bevinding staat als nieuw item in **[Backlog](naslag/begrippen.md#backlog)**.

## Opruimen na de les

Ben je klaar met oefenen? Ruim dan op:

- Gebruikte je een testrepository? Verwijder die in GitHub als je klaar bent.
- Wil je de wijziging niet houden? Typ dan `remove <key> <reden>` voor items die nog niet live zijn.

## Wat je nu kunt

Goed gedaan. Je bracht één item door alle stappen.

Je nam zes besluiten: doel, ready, Next, plan, pull request en Go. Vier besluiten gelden alleen voor dit item: doel, ready, plan en pull request. Twee besluiten gelden voor een groep items en tellen apart: Next (het [aanvullen](naslag/begrippen.md#aanvullen)) en de Go. In een team komt er per item een vijfde besluit bij: een andere persoon keurt de pull request goed. Dat zijn de vijf [beslismomenten](naslag/begrippen.md#beslismoment) per item van [De weg van een verzoek naar productie](01-hoe-het-werkt.md#de-beslismomenten-van-een-klein-item).

Lees verder in [Kanban](werkprocessen/kanban.md) of [Rollen en hun taken](04-rollen.md).
