---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Bug en hotfix per werkproces
---

# Bug en hotfix per werkproces

> **In het kort**
>
> * Een [bug](../naslag/begrippen.md#bug) schaadt productie nu niet. Hij gaat door het [backlog-deel](../naslag/begrippen.md#backlog-deel), zoals een [story](../naslag/begrippen.md#story).
> * Een hotfix is een fix voor een fout die productie nu schaadt. Hij start met een melding van een gebruiker.
> * Een hotfix gaat altijd eerst naar [main](../naslag/begrippen.md#main). Mag ander werk op main nog niet live, dan gaat daarna een kopie naar een releasebranch.

Vind je een fout, dan wil je weten welke weg de fix gaat. Deze pagina toont per [werkproces](../naslag/begrippen.md#werkproces) welke [kolommen](../naslag/begrippen.md#kolom) een bug en een hotfix doorlopen, wie beslist en welke git-stappen er zijn.

Lees eerst [Een bug melden](../howto/bug-melden.md) en [Een hotfix uitbrengen](../howto/hotfix.md) voor de stappen op het bord. Hier begin je met wat overal gelijk is. Daarna kies je de route van een hotfix, en zoek je je eigen werkproces op.

## Wat in elk werkproces gelijk is

- Een bug-item heeft een [Behaviour spec](../naslag/begrippen.md#behaviour-spec): de regels en voorbeelden van het gewenste gedrag. Daarin staat de regel die de fout breekt. Het item wacht in **Backlog** tot de [Product Owner](../naslag/begrippen.md#product-owner) `ready <key>` typt. Met dat woord keurt de Product Owner het item goed. Het gaat dan naar de kolom **Ready**: klaar om te bouwen.
- Vind je een bug tijdens het werk aan een ander item? Dan kies je waar je hem oplost. Dat kan in deze [run](../naslag/begrippen.md#run): de werkgang van de agent aan het andere item. Of het kan in een nieuw item. Een nieuw item krijgt pas een branch als iemand het [oppakt](../naslag/begrippen.md#oppakken).
- Er loopt maximaal één hotfix tegelijk. Een tweede hotfix mag alleen als de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) hem voorrang geeft met `expedite <key> over <eerste key>`. De incident-eigenaar is de persoon die bij een storing in productie beslist.
- Een hotfix herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog. De [reviewer](../naslag/begrippen.md#reviewer) en de [Release Manager](../naslag/begrippen.md#release-manager) controleren dat in de wijziging.
- De [agent](../naslag/begrippen.md#ai-agent) maakt de branch `hotfix/<key>-<slug>` van main. In de teamprocessen voegt een persoon samen. In Autonoom voegt de git-server samen na de Go. De Go is het besluit van de Release Manager dat een wijziging live mag. Go is hier geen programmeertaal. De agent voegt nooit samen.

## Twee routes voor een hotfix

Een hotfix gaat altijd eerst naar main. Wat daarna gebeurt, hangt af van wat er al op main staat. Samengevoegd is nog niet live: werk op main gaat pas live na een Go. Daarom zijn er twee routes.

Een releasebranch is een branch voor één versie die in productie staat. Cherry-pick kopieert een commit naar een andere branch. Een squash voegt alle commits van een branch samen tot één commit op main.

| Route | Wanneer | Git-stappen |
|---|---|---|
| Route A | Op main staat geen werk dat nog wacht op de Go | Een branch van main, een pull request, een squash naar main, de Go, de uitrol |
| Route B | Main bevat werk dat nog wacht op de Go | Eerst route A tot en met de squash naar main. Daarna een releasebranch van de tag in productie, met een kopie van de fix. |

Bij route B maakt de incident-eigenaar de releasebranch `release/<tag in productie>`. Dat is de tag van de versie die nu in productie staat. De agent opent een tweede pull request: `hotfix/<key>-pick` met `git cherry-pick -x` van de squash-commit. De reviewer van de eerste pull request keurt ook de tweede goed en voegt hem samen. De Go zet een nieuwe tag op de releasebranch. Het andere werk op main gaat pas live als het zelf een Go krijgt.

Zet een fix nooit alleen op de releasebranch. De fix gaat altijd eerst naar main. Een releasebranch kan dezelfde serverregels krijgen als main. Lees [Twee afspraken voor elke repository](overzicht.md#twee-afspraken-voor-elke-repository).

![Route B. Drie rijen: main, hotfix/K20 en release/v1.4. De fix gaat met squash naar main. Pull request 2 brengt een kopie naar release/v1.4.](../img/git-hotfix-releasebranch.svg "Route B: de fix gaat eerst naar main, daarna gaat een kopie naar een releasebranch van de tag in productie.")

Het diagram toont drie rijen: main, hotfix/K20 en release/v1.4. Op main staat v1.4 in productie, en K12 wacht nog op de Go. De fix K20 gaat met pull request 1 en een squash naar main. Daarna start release/v1.4 bij tag v1.4. Pull request 2 zet met een cherry-pick een kopie van K20 op release/v1.4. Daar gaat v1.4.1 naar productie, zonder K12.

Nu je de twee routes kent, zoek je hieronder je eigen werkproces op. Elke tabel noemt de kolommen, wie beslist en de git-stappen.

In de vier teamprocessen is er één kolom waar werk op main wacht op de Go. Bij de hotfix staat die kolom in de laatste cel. Is die kolom leeg, dan volg je route A. Staat er werk in, dan volg je route B. Wat elke kolom betekent, lees je in [Statussen per werkproces en tracker](../naslag/statussen.md).

## Kanban

| Soort werk | Kolommen | Wie beslist | Git-stappen |
|---|---|---|---|
| Bug melden | **Backlog**, **Refining**, **Ready**, **Next** | De Product Owner zegt `ready <key>` en zet het item in **[Next](../naslag/begrippen.md#next)** met `commit <keys>`. Dat is een beslissingswoord, geen git-commit: zo belooft het team het item | Nog geen branch |
| Bug oplossen | **In progress**, **In review**, **Ready to release**, **Done** | Een developer pakt het item, een andere developer voegt samen, de Release Manager geeft de Go | Een branch `fix/<key>-<slug>` van main. De eerste test faalt voor de fix. Een squash naar main. |
| Hotfix | **Backlog**, dan direct **In progress**, **In review**, **Ready to release**, **Done** | De incident-eigenaar geeft voorrang ([expedite](../naslag/begrippen.md#expedite)) met `expedite <key>`, een andere developer voegt samen, de Release Manager geeft de Go | Route A als **Ready to release** leeg is. Route B als **Ready to release** werk zonder Go bevat. |

## Scrum met AI

| Soort werk | Kolommen | Wie beslist | Git-stappen |
|---|---|---|---|
| Bug melden | **Backlog**, **Refining**, **Ready**, **[Sprint Backlog](../naslag/begrippen.md#sprint-backlog)** | De Product Owner zegt `ready <key>`, de developers kiezen het item in de [Sprint Planning](../naslag/begrippen.md#sprint-planning) | Nog geen branch |
| Bug oplossen | **In progress**, **In review**, **Done**, **Released** | Een developer pakt het item, een andere developer voegt samen, de Release Manager geeft de Go | Een branch `fix/<key>-<slug>` van main. De eerste test faalt voor de fix. Een squash naar main. |
| Hotfix | **Backlog**, dan direct **In progress**, **In review**, **Done**, **Released** | De incident-eigenaar zegt `expedite <key>`, een andere developer voegt samen, de Release Manager geeft de Go | Route A als **Done** leeg is. Route B als **Done** werk zonder Go bevat. |

Een bug die tijdens de sprint binnenkomt, kan de sprint in. De Product Owner hoort het dan. Rolt het team uit met [Release Flow](../naslag/begrippen.md#release-flow), dan is de releasebranch van de sprint de releasebranch van route B.

## Scrumban

| Soort werk | Kolommen | Wie beslist | Git-stappen |
|---|---|---|---|
| Bug melden | **Backlog**, **Refining**, **Ready**, **Design** | De Product Owner zegt `ready <key>`, een developer met een vrije plek onder de [kolomlimiet](../naslag/begrippen.md#kolomlimiet) pakt het item | Nog geen branch |
| Bug oplossen | **Design**, **Build**, **Review**, **Release**, **Done** | Een developer pakt het item, een andere developer voegt samen, de Release Manager geeft de Go | Een branch `fix/<key>-<slug>` van main. De eerste test faalt voor de fix. Een squash naar main. |
| Hotfix | **Backlog**, dan direct **Build**, **Review**, **Release**, **Done** | De incident-eigenaar zegt `expedite <key>`, een andere developer voegt samen, de Release Manager geeft de Go | Route A als **Release** leeg is. Route B als **Release** werk zonder Go bevat. |

## Standaard Agile

| Soort werk | Kolommen | Wie beslist | Git-stappen |
|---|---|---|---|
| Bug melden | **Backlog**, **Refining**, **Ready**, **In progress** | De Product Owner zegt `ready <key>`, de developers kiezen het item in de planning van de [iteratie](../naslag/begrippen.md#iteratie) | Nog geen branch |
| Bug oplossen | **In progress**, **In review**, **Merged**, **Done** | Een developer pakt het item, een andere developer voegt samen, de Release Manager geeft de Go | Een branch `fix/<key>-<slug>` van main. De eerste test faalt voor de fix. Een squash naar main. |
| Hotfix | **Backlog**, dan direct **In progress**, **In review**, **Merged**, **Done** | De incident-eigenaar zegt `expedite <key>`, een andere developer voegt samen, de Release Manager geeft de Go | Route A als **Merged** leeg is. Route B als **Merged** werk zonder Go bevat. |

Een bug kan ook later in de iteratie komen, met een ja van de Product Owner.

## Autonoom

| Soort werk | Kolommen | Wie beslist | Git-stappen |
|---|---|---|---|
| Bug melden | **Backlog**, **Refining**, **Ready** | De [aanvrager](../naslag/begrippen.md#aanvrager) keurt de [intake](../naslag/begrippen.md#intake) goed. Een bug die niet zonder toezicht kan, bouwt de [proceseigenaar](../naslag/begrippen.md#proceseigenaar) met de agent in een [sessie met toezicht](../naslag/begrippen.md#sessie-met-toezicht) | Nog geen branch |
| Bug oplossen | **Building**, **Verifying**, **Awaiting Go**, **Releasing**, **Done** | De [bezorg-agent](../naslag/begrippen.md#bezorg-agent) bouwt, de Release Manager geeft de Go op de server | Een branch `fix/<key>-<slug>` van main. De eerste test faalt voor de fix. Na de Go een squash naar main. |
| Hotfix | **Backlog**, dan direct **Building**, **Verifying**, **Awaiting Go**, **Releasing**, **Done** | De agent begint direct na de melding. [Check 1](../naslag/begrippen.md#check-1): de Release Manager keurt het onderzoek goed. Check 2: dezelfde Release Manager geeft de Go op die commit. Dat kan elke persoon zijn, bijvoorbeeld een engineer | Een branch `hotfix/<key>-<slug>` van main en één pull request, eerst met het onderzoek en daarna met de fix. Na de Go volgen de squash naar main en de uitrol. |

Een hotfix blijft in het autonome proces. De agent begint direct, ook zonder toezicht. Hij zet zijn onderzoek in de pull request: de oorzaak, de impact en de omvang van de fix. Na check 1 bouwt hij de fix.

De hotfix staat eerst in de rij voor de Go. Pas na de Go komt hij op main. Lees [Hotfix in het autonome proces](../howto/hotfix.md#hotfix-in-het-autonome-proces).

Het [bot-account](../naslag/begrippen.md#bot-account) van de agent pusht elke commit. Zo is de Release Manager bij check 1 en bij de Go nooit de maker. Werk dat niet zonder toezicht kan, blijft in deze repository. De proceseigenaar bouwt het met de agent in een sessie met toezicht, met dezelfde regels.

Zo bevat main alleen versies met een Go. Een [rollback](../naslag/begrippen.md#rollback) zet productie terug op de vorige versie. Zo komt er nooit werk zonder Go live. Eén repository volgt één werkproces: lees [Twee afspraken voor elke repository](overzicht.md#twee-afspraken-voor-elke-repository).

Bronnen:

- [git-scm.com, git cherry-pick](https://git-scm.com/docs/git-cherry-pick)
- [Microsoft Learn, Git branching guidance](https://learn.microsoft.com/en-us/azure/devops/repos/git/git-branching-guidance)
- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [Thomson, Release Flow](https://devblogs.microsoft.com/devops/release-flow-how-we-do-branching-on-the-vsts-team/)
- Ontwerp van de werkprocessen: de git-regels per werkproces. Ook de procesbestanden van de werkprocessen. De besluiten van de eigenaar van de werkprocessen over hotfixes en de start van een hotfix. Ook die over één werkproces per repository en de serverregels voor releasebranches. En die over het bot-account van de agent en werk dat niet zonder toezicht kan.

## Lees verder

- [Een hotfix uitbrengen](../howto/hotfix.md)
- [Een bug melden](../howto/bug-melden.md)
- [Een wijziging terugdraaien](terugdraaien.md)
