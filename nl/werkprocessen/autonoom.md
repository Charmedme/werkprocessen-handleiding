---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Autonoom
---

# Autonoom: werkwijze, rollen en bord

![Een lopende band in een glazen gang. Agents werken binnen, een persoon staat aan het begin en aan het eind.](../illustraties/10Autonomous.png)

> **In het kort**
>
> * Een mens beslist alleen bij de [intake](../naslag/begrippen.md#intake) en bij de Go voor productie. De Go is het besluit dat de wijziging live mag. Go is hier geen programmeertaal. Bij een [hotfix](../naslag/begrippen.md#hotfix) keurt de [Release Manager](../naslag/begrippen.md#release-manager) ook het onderzoek goed.
> * Daartussen werken agents, met [harde checks](../naslag/begrippen.md#harde-check) in plaats van mensen.
> * Alleen voor kleine, duidelijke en testbare verzoeken.

Op deze pagina lees je hoe het autonome proces werkt. Eerst zie je wanneer Autonoom bij je past. Daarna lees je hoe het [bord](../naslag/begrippen.md#bord) eruitziet, hoe een [item](../naslag/begrippen.md#item) erover gaat en wie wat beslist.

## Wanneer kies je Autonoom?

Kies Autonoom als:

- De meeste verzoeken zijn klein en duidelijk, met criteria die een machine kan controleren.
- De repository heeft continuous delivery. Elke versie op [main](../naslag/begrippen.md#main) kan meteen naar productie, de tests zijn snel, en een [pipeline](../naslag/begrippen.md#pipeline) kan een [rollback](../naslag/begrippen.md#rollback) doen.
- De git-server kan verplichte checks afdwingen. Hij kan ook een goedkeuring van een andere persoon eisen die alleen voor precies die ene [commit](../naslag/begrippen.md#commit) geldt.

Kies een ander [werkproces](../naslag/begrippen.md#werkproces) als:

- Het meeste werk raakt beveiliging, persoonsgegevens, inloggen, productiegegevens of geld. Zo'n item kan niet zonder toezicht. De [proceseigenaar](../naslag/begrippen.md#proceseigenaar) bouwt het dan met de agent, in een [sessie met toezicht](../naslag/begrippen.md#sessie-met-toezicht).
- Het werk is groot of vaag: [epics](../naslag/begrippen.md#epic), nieuwe schermontwerpen of architectuurbesluiten.
- Het team kan niet meten hoe het werk loopt.
- De git-server kan geen Go afdwingen. De [wizard](../naslag/begrippen.md#wizard) weigert dit werkproces dan.

## Het bord van Autonoom

Past Autonoom bij je? Dan werk je op het bord hieronder.

![Het bord van Autonoom: acht kolommen in twee delen, met de overdracht tussen Refining en Ready en een voorbeeldkaart per kolom.](../img/autonoom-bord.svg "Het bord van Autonoom. Kolom 1 tot 3 zijn het backlog-deel, de rest is het ontwikkeldeel van Autonoom.")

Dit is het ene bord van een repository met het autonome proces. Het heeft acht kolommen, genummerd van links naar rechts:

- **Kolom 1 tot 3, het backlog-deel**: Backlog, Refining en Ready. Deze kolommen zijn in elk werkproces gelijk.
- **Kolom 4 tot 8, het ontwikkeldeel van Autonoom**: Building, Verifying, Awaiting Go, Releasing en Done.

De [overdracht](../naslag/begrippen.md#overdracht) ligt tussen [Refining](../naslag/begrippen.md#refining) en Ready. In het autonome proces is die overdracht deel van de intake. Na Ready werken agents tot **Awaiting Go**. Daar wacht het item op de [Release Manager](../naslag/begrippen.md#release-manager).

Elke kaart toont de titel en een paar velden, bijvoorbeeld welke agent eraan werkt. Er is geen [vlag](../naslag/begrippen.md#vlag) "geblokkeerd": een item met een probleem gaat terug naar Refining. Boven elke [kolom](../naslag/begrippen.md#kolom) staan het aantal items en de [kolomlimiet](../naslag/begrippen.md#kolomlimiet). De legenda onder de tekening noemt elk teken. [Done](../naslag/begrippen.md#done) betekent hier: live en samengevoegd.

| Kolom van het ontwikkeldeel | Kolomlimiet (startwaarde) | Betekenis |
|---|---|---|
| **Building** | 2 | De [bezorg-agent](../naslag/begrippen.md#bezorg-agent) bouwt het item. |
| **Verifying** | 2 | De [review-agent](../naslag/begrippen.md#review-agent) en [CI](../naslag/begrippen.md#ci) controleren het item. |
| **Awaiting Go** | 3 | Het item wacht op de Go van de Release Manager. |
| **Releasing** | 1 | De pipeline zet het item live. |
| **Done** | geen | Het item is live en samengevoegd. |

De kolomlimieten zijn startwaarden. Het team stelt ze bij in de [autonomie-review](../naslag/begrippen.md#autonomie-review). Ready heeft geen kolomlimiet, wel een [verfijnstop](../naslag/begrippen.md#verfijnstop) van 6 items. Een item dat 14 werkdagen in Ready staat, gaat terug naar Refining. De kolommen van het [backlog-deel](../naslag/begrippen.md#backlog-deel) staan in [Het backlog-deel](../02-de-backlog.md).

Niet op het bord:

- **Tracking**: hier staat een [feature](../naslag/begrippen.md#feature) zolang de agents de [kind-items](../naslag/begrippen.md#kind-item) bouwen. Er staan maximaal 2 features.
- **[Removed](../naslag/begrippen.md#removed)**: een item dat weg is, dubbel is of teruggedraaid is.

## Zo gaat een item door Autonoom

Je kent nu de kolommen. Nu volg je één item over het bord.

![Eén item door Autonoom na de overdracht, van boven naar beneden.](../img/autonoom-item.svg "Eén item door Autonoom. Elke zeshoek is een besluit van een mens.")

Het diagram begint bij het verzoek. De aanvrager keurt de intake goed. Daarna werken agents tot de Release Manager de Go geeft.

1. De [aanvrager](../naslag/begrippen.md#aanvrager) doet de intake in één zitting. Dat zijn het doel en de grenzen, de vragen, `ready <key>` en de goedkeuring van de intake-pull request. Die pull request bevat het item als bestand, met het doel, de grenzen en de antwoorden. Met `ready <key>` zegt de aanvrager: het item is klaar om te bouwen.
2. Is er een plek vrij, dan neemt de bezorg-agent het bovenste item dat zonder toezicht kan. Het item gaat naar **Building**. Een item dat niet zonder toezicht kan, pakt de proceseigenaar zelf op met `pull <key>`.
3. De agent bouwt test-first en opent de [pull request](../naslag/begrippen.md#pull-request). Slagen de scripts van de [eindcontrole](../naslag/begrippen.md#eindcontrole), dan gaat het item naar **Verifying**.
4. De review-agent kijkt de wijziging na met een verse blik. Bij een rode check bouwt de agent opnieuw, maximaal twee rondes.
5. Zijn de checks groen op de testomgeving (staging), dan zet CI het item in **Awaiting Go**.
6. De Release Manager keurt goed op de git-server. Dat is de Go. Het item gaat naar **Releasing** en de pipeline zet het live. Na een groene controle zet CI het item op **Done**.

Na elk besluit zet de [verplaatsstap](../naslag/begrippen.md#verplaatsstap) (gepland) het item in de volgende kolom. Een check controleert of jouw besluit er is.

## Rollen in Autonoom

Bij elke stap hoort een rol. Voor het autonome proces bestaat geen methode met rollen. Dit ontwerp heeft vier verplichte rollen voor mensen. Dat zijn de aanvrager, de Release Manager, de proceseigenaar en de DevOps Engineer. Agents doen de rest.

| Rol | Nodig | Wat de rol doet in Autonoom |
|---|---|---|
| [Product Owner](../naslag/begrippen.md#product-owner) (aanvrager) | Verplicht | Doet de intake: doel, grenzen, ready en goedkeuring van de intake-pull request. |
| Release Manager | Verplicht | Geeft de Go op de git-server, per item. Keurt bij een hotfix ook het onderzoek goed (check 1). Dat kan elke persoon zijn, bijvoorbeeld een engineer. Is de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). |
| Tech Lead / Architect (proceseigenaar) | Verplicht | Bepaalt de regels, de grenzen en de [noodstop](../naslag/begrippen.md#noodstop) en leidt de autonomie-review. Bouwt werk dat niet zonder toezicht kan met de agent, in een sessie met toezicht. |
| DevOps Engineer | Verplicht | Bouwt en onderhoudt de pipeline en de [serverinstellingen](../naslag/begrippen.md#serverinstelling). Zonder die checks weigert de wizard dit werkproces. |
| [AI-agent](../naslag/begrippen.md#ai-agent) | Verplicht | Bouwt als bezorg-agent en controleert als review-agent. Neemt nooit een besluit. |
| Business Analyst | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |

Andere rollen zijn in Autonoom niet nodig en staan hier niet. Meer over elke rol staat in [Rollen en hun taken](../04-rollen.md).

### Als je alleen werkt

Je combineert de vier rollen voor mensen: aanvrager, Release Manager, proceseigenaar en DevOps Engineer. De agent schrijft en pusht elke wijziging met een eigen [bot-account](../naslag/begrippen.md#bot-account). Ook in een sessie met toezicht en bij een hotfix pusht alleen de bot. De bot maakt de wijziging, dus jij bent de tweede persoon die goedkeurt. Dat doe je bij de intake, bij de goedkeuring van een onderzoek en bij de Go. Die regel blijft hard.

Dat kan alleen op een git-server die de Go afdwingt. Kan de server dat niet, dan weigert de wizard dit werkproces en biedt [Kanban](../naslag/begrippen.md#kanban) aan.

## Vaste momenten in Autonoom

Naast het werk aan de items zijn er een paar vaste momenten.

| Moment | Wanneer | Hoe lang | Wie |
|---|---|---|---|
| Intake | Als er een verzoek is | 30 minuten per verzoek | Aanvrager en AI-agent |
| Oppakken door een agent | Bij een vrije plek, na de merge van de intake | geen vergadering | AI-agent, CI en review-agent |
| Onderzoek van een hotfix goedkeuren | Als de agent het onderzoek van een hotfix klaar heeft | per hotfix | Release Manager |
| Go-check | Als een item in **Awaiting Go** staat | 15 minuten per item | Release Manager en AI-agent |
| Dagoverzicht | Elke werkdag | geen vergadering | AI-agent |
| Autonomie-review | Na een rollback, een [no-go](../naslag/begrippen.md#no-go), te veel mislukte releases of 20 items in Done, en minstens elke maand | 30 minuten | Proceseigenaar |
| [Postmortem](../naslag/begrippen.md#postmortem) | Na elke rollback | 30 minuten | Proceseigenaar en AI-agent |

## Als een item teruggaat

Niet elk item gaat in één keer door. Deze tabel geldt alleen voor Autonoom. Ze toont per kolom wanneer een item naar een eerdere kolom gaat. De stappen vooruit staan in [Zo gaat een item door Autonoom](#zo-gaat-een-item-door-autonoom).

| Kolom | Terug naar |
|---|---|
| **Ready** | Geen |
| **Building** | Refining, bij een vraag, een te groot item of een mislukte [run](../naslag/begrippen.md#run) |
| **Verifying** | Building, bij een rode check. Refining, na 2 rondes. |
| **Awaiting Go** | Refining of Removed, bij een no-go. Refining, zonder Go na 5 werkdagen. |
| **Releasing** | Removed, bij een rode controle |
| **Done** | Geen |

Een bevinding na de release wordt een nieuw verzoek in [Backlog](../naslag/begrippen.md#backlog).

## Wie beslist wat in Autonoom

Hier zie je alle besluiten van Autonoom bij elkaar.

| Besluit | Wie | Hoe vaak |
|---|---|---|
| Intake: doel, grenzen, ready en de intake-pull request | Aanvrager | per item |
| Go voor productie | Release Manager | per item |
| Regels en grenzen van het werkproces | Proceseigenaar | bij het inrichten en per autonomie-review |
| Stop van een item, of de noodstop | Aanvrager of proceseigenaar | per geval |
| Een hotfix-taak maken uit een melding van een gebruiker | De servicedesk of een andere persoon die de wizard daarvoor noemt | per melding |
| Het onderzoek van een hotfix goedkeuren | Release Manager (zie [Een hotfix uitbrengen](../howto/hotfix.md#wie-keurt-het-onderzoek-goed)) | per hotfix |
| Een item bouwen in een sessie met toezicht | Proceseigenaar | per item |

## Bug en hotfix in Autonoom

Ook een fout gaat over het bord. Een [bug](../naslag/begrippen.md#bug) en een hotfix volgen elk een eigen weg.

Een bug volgt de intake, net als elk verzoek. Alleen een kleine, duidelijke bug past in een run zonder toezicht. Een bug die niet past, blijft in deze repository. De proceseigenaar bouwt hem met de agent, in een sessie met toezicht. Lees [Een bug melden](../howto/bug-melden.md).

Een hotfix herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog.

Eén repository heeft één werkproces. Een hotfix blijft daarom in het autonome proces. Zo verloopt hij:

1. Een gebruiker meldt een fout. De servicedesk of een andere persoon maakt de hotfix-taak.
2. De agent begint direct, ook zonder toezicht. Hij werkt op een eigen [branch](../naslag/begrippen.md#branch) vanaf main.
3. De agent onderzoekt de oorzaak, de impact en de omvang van de fix. Dat zet hij in de pull request.
4. [Check 1](../naslag/begrippen.md#check-1): de Release Manager controleert het onderzoek en keurt het goed op de git-server.
5. De agent bouwt de fix in dezelfde pull request. De checks moeten groen zijn.
6. Check 2: de Release Manager geeft de Go op precies die commit. De hotfix staat vooraan in de rij voor de Go.
7. Pas na de Go gaat de fix naar main en naar productie.

Er loopt maximaal één hotfix tegelijk. Zo bevat main alleen versies met een Go. Een rollback zet dus nooit werk zonder Go live. De stappen staan in [Een hotfix uitbrengen](../howto/hotfix.md#hotfix-in-het-autonome-proces). De git-stappen staan in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#autonoom).

## De harde checks van Autonoom

Sommige regels bewaakt een check. Zo'n check houdt een stap tegen als iets niet klopt.

- De intake moet compleet zijn: een script controleert de velden en de [risicoklasse](../naslag/begrippen.md#risicoklasse).
- De goedkeuring van de intake komt van een [code-eigenaar](../naslag/begrippen.md#code-eigenaar) op de git-server.
- De Go hoort bij één commit en staat op de git-server.
- Na een mislukte controle rolt de pipeline terug. Het item gaat naar **Removed**.
- De diff van een hotfix blijft binnen de paden die check 1 goedkeurde. Een script controleert dat.
- Het bot-account pusht alle commits. Pusht een persoon toch, dan telt de goedkeuring van die persoon niet.
- Een noodstop zet het werkproces uit. Gaat te veel mis, dan stopt het werkproces zelf.
- Agents draaien in een container met grenzen aan tijd en budget.

Lees wat elke check doet in [Harde checks per werkproces](../naslag/harde-checks.md).

## Wat Autonoom anders doet dan de andere werkprocessen

Tot slot zie je waarin Autonoom verschilt van de andere werkprocessen.

- Geen mens tussen de intake en de Go, behalve bij een hotfix. Een item dat een vraag heeft, gaat terug naar **Refining**. Een item dat niet zonder toezicht kan, bouwt de proceseigenaar met de agent in een sessie met toezicht. Daarbij gelden dezelfde regels: pull request, checks, de Go op de commit en pas dan samenvoegen.
- Een hotfix heeft twee checks van mensen: de goedkeuring van het onderzoek en de Go. De Release Manager doet beide.
- Main bevat alleen versies met een Go, ook na een hotfix.
- Er is geen overdracht naar een ander werkproces. Al het werk blijft in deze repository.
- De wizard raadt dit werkproces nooit aan. Jij kiest het, en de wizard controleert eerst elke voorwaarde.

Bron: het procesbestand en de procesbeschrijving van dit werkproces (20 december 2026). Ook besluiten van de eigenaar over de start van een hotfix en het bot-account van de agent. En over werk dat niet zonder toezicht kan. De rollen: het onderzoek naar rollen per werkproces (20 december 2026).

## Lees verder

- [Git in de werkprocessen](../git/overzicht.md)
- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [De overdracht](../03-de-overdracht.md)
- [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#autonoom)
- [Statussen per werkproces en tracker](../naslag/statussen.md)
