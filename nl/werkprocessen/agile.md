---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Standaard Agile
---

# Standaard Agile: werkwijze, rollen en bord

![Twee mensen lopen een trap met vier gelijke treden op. Op elke trede staat iets dat klaar is.](../illustraties/09Agile.png)

> **In het kort**
>
> * Het lichtste [werkproces](../naslag/begrippen.md#werkproces): [iteraties](../naslag/begrippen.md#iteratie) en twee [kolomlimieten](../naslag/begrippen.md#kolomlimiet) in het [ontwikkeldeel](../naslag/begrippen.md#ontwikkeldeel), op In progress en In review. Een iteratie duurt 1 week (1 tot 3 mensen) of 2 weken (4 tot 9 mensen).
> * In de iteratieplanning kiezen de [developers](../naslag/begrippen.md#developer) klare [items](../naslag/begrippen.md#item) voor de iteratie.
> * De [wizard](../naslag/begrippen.md#wizard) kiest dit werkproces als geen ander beter past.

Op deze pagina lees je hoe een team met Standaard Agile werkt. Eerst zie je wanneer Standaard Agile bij je past. Daarna lees je hoe het [bord](../naslag/begrippen.md#bord) eruitziet, hoe een item erover gaat en wie wat beslist.

## Wanneer kies je Standaard Agile?

Kies Standaard Agile als:

- Het team kan het meeste werk één tot twee weken vooruit plannen.
- Het team wil zo weinig mogelijk proces.

Kies een ander werkproces als:

- Het meeste werk komt onverwacht binnen. Kies dan [Kanban](../naslag/begrippen.md#kanban).
- Het team wil een voorspelbare [doorlooptijd](../naslag/begrippen.md#doorlooptijd). Kies dan Kanban of Scrumban.

## Het bord van Standaard Agile

Past Standaard Agile bij je? Dan werk je op het bord hieronder.

![Het bord van Standaard Agile: zeven kolommen in twee delen, met de overdracht tussen Refining en Ready en een voorbeeldkaart per kolom.](../img/agile-bord.svg "Het bord van Standaard Agile. Kolom 1 tot 3 zijn het backlog-deel, de rest is het ontwikkeldeel van Standaard Agile.")

Dit is het ene bord van een team met Standaard Agile. Het heeft zeven kolommen, genummerd van links naar rechts:

- **Kolom 1 tot 3, het backlog-deel**: Backlog, Refining en Ready. Deze kolommen zijn in elk werkproces gelijk.
- **Kolom 4 tot 7, het ontwikkeldeel van Standaard Agile**: In progress, In review, Merged en Done.

De [overdracht](../naslag/begrippen.md#overdracht) ligt tussen [Refining](../naslag/begrippen.md#refining) en Ready. Daar zegt de [Product Owner](../naslag/begrippen.md#product-owner) `ready`: het item is klaar om te bouwen. De iteratie en "geblokkeerd" zijn velden op de kaart, geen [kolommen](../naslag/begrippen.md#kolom).

Elke kaart toont de titel en een paar velden, bijvoorbeeld de iteratie en de developer. Boven elke kolom staan het aantal items en de kolomlimiet. De legenda onder de tekening noemt elk teken. [Done](../naslag/begrippen.md#done) betekent in Standaard Agile: live.

| Kolom van het ontwikkeldeel | Kolomlimiet (startwaarde) | Betekenis |
|---|---|---|
| **In progress** | 3 (aantal developers) | De agent ontwerpt en bouwt het item, met het commando `/flow`. |
| **In review** | 2 (aantal [reviewers](../naslag/begrippen.md#reviewer), alleen werken: 1) | Het item wacht op de review van een andere developer. |
| **Merged** | geen | Het item is samengevoegd en wacht op de Go: het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat het item naar productie mag. Go is hier geen programmeertaal. |
| **Done** | geen | Het item is live en de [controle na de release](../naslag/begrippen.md#controle-na-de-release) is groen. |

De kolomlimieten zijn startwaarden voor een team van 3 developers en 2 reviewers. Het team stelt ze bij in de eerste review. Ready heeft geen kolomlimiet en geen [verfijnstop](../naslag/begrippen.md#verfijnstop). De kolommen van het [backlog-deel](../naslag/begrippen.md#backlog-deel) staan in [Het backlog-deel](../02-de-backlog.md). Niet op het bord: **[Removed](../naslag/begrippen.md#removed)**, voor een item dat niet nodig, dubbel of gesplitst is.

## Zo gaat een item door Standaard Agile

Je kent nu de kolommen. Nu volg je één item over het bord.

![Eén item door Standaard Agile na de overdracht, van boven naar beneden.](../img/agile-item.svg "Eén item door Standaard Agile. Elke zeshoek is een besluit van een mens.")

Het diagram begint in **Ready**. In de iteratieplanning krijgt het item het veld van de iteratie. Daarna beslissen de developer, de reviewer en de Release Manager.

1. In de iteratieplanning bepaalt de Product Owner de volgorde en kiezen de developers met `commit <keys>`. Dat is een [beslissingswoord](../naslag/begrippen.md#beslissingswoord), geen git-commit: de developers kiezen deze items voor de iteratie. Het item krijgt het veld van de iteratie en blijft in **Ready**.
2. Een developer typt `/flow <key>`. Het item gaat naar **In progress**.
3. De agent maakt een plan. De developer keurt het plan goed.
4. De agent bouwt test-first en controleert het resultaat.
5. De developer typt `pr <key>`. Het item gaat naar **In review**.
6. De reviewer keurt goed en voegt samen. Het item gaat naar **Merged**.
7. De Release Manager typt `go <key>`. Na een groene controle gaat het item naar **Done**.

Na elk besluit zet de [verplaatsstap](../naslag/begrippen.md#verplaatsstap) (gepland) het item in de volgende kolom. Een check controleert of jouw besluit er is.

## Rollen in Standaard Agile

Bij elke stap hoort een rol. Het Agile Manifesto noemt geen rollen. Deze opzet gebruikt een Product Owner en developers, zonder [Scrum Master](../naslag/begrippen.md#scrum-master).

| Rol | Nodig | Wat de rol doet in Standaard Agile |
|---|---|---|
| Product Owner | Verplicht | Zegt ready en bepaalt de volgorde in de iteratieplanning. |
| Developer | Verplicht | Kiest items in de iteratieplanning, start een item, keurt het plan goed en opent de [pull request](../naslag/begrippen.md#pull-request). |
| Reviewer | Verplicht | Keurt de pull request van een andere developer goed en voegt hem samen. |
| Release Manager | Verplicht | Geeft de Go voor productie, per release. Dat mag de Product Owner zijn. |
| [AI-agent](../naslag/begrippen.md#ai-agent) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| Business Analyst | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| Product Manager | Optioneel | Beslist bij een [epic](../naslag/begrippen.md#epic) of [spike](../naslag/begrippen.md#spike) over go (doorgaan), clarify (meer uitleg vragen) of kill (stoppen). De Product Owner neemt deze rol erbij. |
| UX Designer | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| Tech Lead / Architect | Optioneel | Keurt een technisch ontwerp goed, alleen bij een architectuursignaal. |
| Test Engineer | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een [verse agent](../naslag/begrippen.md#verse-agent) de testblik. |
| QA Engineer | Optioneel | Verbetert de checks en de [kwaliteitspoorten](../naslag/begrippen.md#kwaliteitspoort), via een pull request. |
| Security Engineer | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de [securityreview](../naslag/begrippen.md#securityreview). |
| DevOps Engineer | Optioneel | Zet bij het inrichten één keer de [serverinstellingen](../naslag/begrippen.md#serverinstelling) aan. |
| [SRE](../naslag/begrippen.md#sre) / Operations | Optioneel | Beslist als [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) over een [hotfix](../naslag/begrippen.md#hotfix). Standaard neemt de Release Manager die rol erbij. |
| Technical Writer | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |

Andere rollen zijn in Standaard Agile niet nodig en staan hier niet. Meer over elke rol staat in [Rollen en hun taken](../04-rollen.md).

### Als je alleen werkt

Alleen werken kan, en die instelling staat standaard aan. Per item beslis je vier keer: doel, ready, plan en pull request. De kolomlimiet van In review is dan 1. Een CI-check met een verse agent vervangt de review van een ander. Dat is een zwakkere check dan een tweede persoon. Jouw Go per release is de check van een mens.

## Vaste momenten in Standaard Agile

Naast het werk aan de items heeft het team een paar vaste momenten.

| Moment | Wanneer | Hoe lang | Wie |
|---|---|---|---|
| Iteratieplanning | Eerste werkdag van de iteratie | 30 minuten per iteratieweek | Product Owner, developers en AI-agent |
| Dagelijkse check | Elke werkdag | geen vergadering maar een lijst, 15 minuten als de lijst erom vraagt | Developers, Product Owner en AI-agent |
| [Verfijnen](../naslag/begrippen.md#verfijnen) | Doorlopend, maximaal 3 rondes per item | geen vergadering | Product Owner, developers en AI-agent |
| Review en [retrospective](../naslag/begrippen.md#retrospective) | Laatste werkdag van de iteratie | 45 minuten per iteratieweek | Product Owner, het hele team en AI-agent |
| Release | Als er werk klaarstaat, minstens één keer per iteratie | geen vergadering | Release Manager, developer en AI-agent |

## Als een item teruggaat

Niet elk item gaat in één keer door. Deze tabel geldt alleen voor Standaard Agile. Ze toont per kolom wanneer een item naar een eerdere kolom gaat. De stappen vooruit staan in [Zo gaat een item door Standaard Agile](#zo-gaat-een-item-door-standaard-agile).

| Kolom | Terug naar |
|---|---|
| **Ready** | Refining, bij een gat in het item |
| **Ready (in de iteratie)** | Ready, zonder het veld van de iteratie, als de iteratie eindigt en het item niet gestart is |
| **In progress** | Refining met `return`, bij een gat in het item |
| **In review** | In progress, bij een wijziging of rode [CI](../naslag/begrippen.md#ci) |
| **Merged** | Geen |
| **Done** | Geen |

Is de controle na de release rood, dan blijft het item in Merged met de [vlag](../naslag/begrippen.md#vlag) "rolled back". Een bevinding na de release wordt een nieuw item in [Backlog](../naslag/begrippen.md#backlog).

## Wie beslist wat in Standaard Agile

Hier zie je alle besluiten van Standaard Agile bij elkaar.

| Besluit | Wie | Hoe vaak |
|---|---|---|
| Doel en ready (backlog-deel) | Product Owner | per item |
| Volgorde en keuze voor de iteratie | Product Owner en developers | per iteratie |
| Plan en openen van de pull request | Developer | per item |
| Review van de pull request | Reviewer | per item |
| Go voor productie | Release Manager | per release |
| Resultaat en acties van de iteratie | Product Owner en het team | per iteratie |

## Bug en hotfix in Standaard Agile

Ook een fout gaat over het bord. Een [bug](../naslag/begrippen.md#bug) en een hotfix volgen elk een eigen weg.

Een bug volgt de gewone weg: Backlog, Refining, Ready, en in de iteratieplanning de iteratie in. Komt een klaar [bug-item](../naslag/begrippen.md#bug) tijdens de iteratie erbij, dan hoort de Product Owner dat. Lees [Een bug melden](../howto/bug-melden.md).

Een hotfix start met een melding van een gebruiker, via de servicedesk of een andere persoon. Hij herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog.

Een hotfix slaat het backlog-deel en de iteratieplanning over. De incident-eigenaar typt `expedite <key>`, en het item gaat van Backlog naar **In progress**. Er loopt maximaal één hotfix tegelijk, en de hotfix mag de kolomlimieten passeren. De review en de Go blijven. Lees [Een hotfix uitbrengen](../howto/hotfix.md). De git-stappen staan in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#standaard-agile).

## De harde checks van Standaard Agile

Sommige regels bewaakt een check. Zo'n check houdt een stap tegen als iets niet klopt.

- De [ready-check](../naslag/begrippen.md#ready-check), de telling van de kolomlimieten en de controle van de volgorde zitten in de verplaatsstap.
- De scripts van de [eindcontrole](../naslag/begrippen.md#eindcontrole) en de [vergrendelde tests](../naslag/begrippen.md#vergrendelde-test) moeten slagen.
- De agent mag niet uitrollen.
- Alleen werken: een CI-check met een verse agent kijkt de code na.
- De [hook](../naslag/begrippen.md#hook) die elk beslissingswoord in het logboek schrijft, draait altijd. De hook die het verplaatsen bewaakt, staat standaard uit. Je kunt hem aanzetten.

Lees wat elke check doet in [Harde checks per werkproces](../naslag/harde-checks.md).

## Wat Standaard Agile anders doet dan de andere werkprocessen

Tot slot zie je waarin Standaard Agile verschilt van de andere werkprocessen.

- Standaard Agile heeft de minste regels: twee kolomlimieten in het ontwikkeldeel (In progress en In review) en vijf vaste momenten. Net als in elk werkproces heeft ook Refining een kolomlimiet, in Standaard Agile van 3 items.
- Er is geen Scrum Master. Iemand uit het team leidt de review, om de beurt.
- De iteratie is een veld op de kaart, geen kolom.
- Je kunt kiezen dat de agent zelf de pull request opent als de scripts slagen.

Bron: het procesbestand en de procesbeschrijving van dit werkproces (20 december 2026). De rollen: het onderzoek naar rollen per werkproces (20 december 2026).

## Lees verder

- [Git in de werkprocessen](../git/overzicht.md)
- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [De overdracht](../03-de-overdracht.md)
- [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#standaard-agile)
- [Statussen per werkproces en tracker](../naslag/statussen.md)
