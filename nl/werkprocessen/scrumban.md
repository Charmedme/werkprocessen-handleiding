---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Scrumban
---

# Scrumban: werkwijze, rollen en bord

![Een bord met kolommen en daarboven een golvend ritme. Kleine tafels onder het bord zijn de reviews.](../illustraties/08Scrumban.png)

> **In het kort**
>
> * Geen [sprint](../naslag/begrippen.md#sprint): het werk stroomt door, met een [kolomlimiet](../naslag/begrippen.md#kolomlimiet) op elke [kolom](../naslag/begrippen.md#kolom) van Design tot en met Release.
> * Wel een vast ritme: een review en een [retrospective](../naslag/begrippen.md#retrospective) om de twee weken.
> * Is **Ready** bijna leeg, dan kiest de [Product Owner](../naslag/begrippen.md#product-owner) nieuwe [items](../naslag/begrippen.md#item) om te [verfijnen](../naslag/begrippen.md#verfijnen).

Op deze pagina lees je hoe een team met Scrumban werkt. Eerst zie je wanneer Scrumban bij je past. Daarna lees je hoe het [bord](../naslag/begrippen.md#bord) eruitziet, hoe een item erover gaat en wie wat beslist.

## Wanneer kies je Scrumban?

Kies Scrumban als:

- Het team doet nu [Scrum](../naslag/begrippen.md#scrum) en wil stap voor stap naar doorlopend werken.
- Er komt veel dringend werk binnen, maar belanghebbenden willen een vaste review.

Kies een ander [werkproces](../naslag/begrippen.md#werkproces) als:

- Een contract vraagt Scrum zoals het in de Scrum Guide staat.
- Belanghebbenden willen per periode een vaste omvang. Kies dan Scrum met AI.
- Het werk is alleen ondersteuning op verzoek, zonder review of retrospective. Kies dan [Kanban](../naslag/begrippen.md#kanban).

## Het bord van Scrumban

Past Scrumban bij je? Dan werk je op het bord hieronder.

![Het bord van Scrumban: acht kolommen in twee delen, met de overdracht tussen Refining en Ready en een voorbeeldkaart per kolom.](../img/scrumban-bord.svg "Het bord van Scrumban. Kolom 1 tot 3 zijn het backlog-deel, de rest is het ontwikkeldeel van Scrumban.")

Dit is het ene bord van een Scrumban-team. Het heeft acht kolommen, genummerd van links naar rechts:

- **Kolom 1 tot 3, het backlog-deel**: Backlog, Refining en Ready. Deze kolommen zijn in elk werkproces gelijk.
- **Kolom 4 tot 8, het ontwikkeldeel van Scrumban**: Design, Build, Review, Release en Done.

De [overdracht](../naslag/begrippen.md#overdracht) ligt tussen [Refining](../naslag/begrippen.md#refining) en Ready. Daar zegt de Product Owner `ready`: het item is klaar om te bouwen. Design en Build zijn twee aparte kolommen, elk met een eigen kolomlimiet.

Elke kaart toont de titel en een paar velden, bijvoorbeeld het type en de [developer](../naslag/begrippen.md#developer). Geblokkeerd is een [vlag](../naslag/begrippen.md#vlag) op de kaart: het item blijft in zijn kolom en telt mee voor de limiet. Boven elke kolom staan het aantal items en de kolomlimiet. De legenda onder de tekening noemt elk teken. [Done](../naslag/begrippen.md#done) betekent in Scrumban: live.

| Kolom van het ontwikkeldeel | Kolomlimiet (startwaarde) | Betekenis |
|---|---|---|
| **Design** | 1 | Het item krijgt technische vragen, een ontwerp en een plan. |
| **Build** | 2 | De agent bouwt het item test-first. |
| **Review** | 1 | Het item wacht op de review van een andere developer. |
| **Release** | 1 | Het item is samengevoegd en wacht op de Go: het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat het item naar productie mag. Go is hier geen programmeertaal. |
| **Done** | geen | Het item is live en de [controle na de release](../naslag/begrippen.md#controle-na-de-release) is groen. |

De kolomlimieten zijn startwaarden voor een team van 3. Design tot en met Release mogen samen maximaal 5 items hebben. Ready heeft geen kolomlimiet, wel een [verfijnstop](../naslag/begrippen.md#verfijnstop) van 3 items en een [bestelpunt](../naslag/begrippen.md#bestelpunt) van 1 item. Het team stelt de getallen bij in de eerste retrospective. De kolommen van het [backlog-deel](../naslag/begrippen.md#backlog-deel) staan in [Het backlog-deel](../02-de-backlog.md).

Naast de acht kolommen is er nog een plek: **In delivery**. Daar staat een [feature](../naslag/begrippen.md#feature) of [epic](../naslag/begrippen.md#epic) zolang het team de [kind-items](../naslag/begrippen.md#kind-item) bouwt. Die plek heeft geen limiet. Niet op het bord: **[Removed](../naslag/begrippen.md#removed)**, voor een item dat niet nodig, dubbel of gesplitst is.

## Zo gaat een item door Scrumban

Je kent nu de kolommen. Nu volg je één item over het bord.

![Eén item door Scrumban na de overdracht, van boven naar beneden.](../img/scrumban-item.svg "Eén item door Scrumban. Elke zeshoek is een besluit van een mens.")

Het diagram begint in **Ready**. Een developer met plek neemt het bovenste item. Daarna beslissen de developer, de reviewer en de Release Manager.

1. Een developer met plek typt `/flow <key>` voor het bovenste item in **Ready**. Het item gaat naar **Design**.
2. De agent stelt technische vragen en maakt een plan. De developer keurt het plan goed. Het item gaat naar **Build**.
3. De agent bouwt test-first en controleert het resultaat.
4. De developer typt `pr <key>`. Het item gaat naar **Review**.
5. De [reviewer](../naslag/begrippen.md#reviewer) keurt goed en voegt samen. Het item gaat naar **Release**.
6. De Release Manager typt `go <key>`. Na een groene controle gaat het item naar **Done**.
7. Daalt Ready tot het bestelpunt, dan kiest de Product Owner met `commit <keys>` de volgende items om te verfijnen. Dat is een [beslissingswoord](../naslag/begrippen.md#beslissingswoord), geen git-commit.

Na elk besluit zet de [verplaatsstap](../naslag/begrippen.md#verplaatsstap) (gepland) het item in de volgende kolom. Een check controleert of jouw besluit er is.

## Rollen in Scrumban

Bij elke stap hoort een rol. Scrumban heeft geen officiële beschrijving van rollen. Deze opzet gebruikt een kleiner schema met de rollen van Scrum.

| Rol | Nodig | Wat de rol doet in Scrumban |
|---|---|---|
| Product Owner | Verplicht | Zegt ready, bepaalt de volgorde van Ready en kiest bij het bestelpunt nieuwe items om te verfijnen. |
| Developer | Verplicht | Start het bovenste item, keurt het plan goed en opent de [pull request](../naslag/begrippen.md#pull-request). |
| Reviewer | Verplicht | Keurt de pull request van een andere developer goed en voegt hem samen. |
| [Flow lead](../naslag/begrippen.md#flow-lead) | Verplicht | Leidt het bordoverleg en de retrospective, en wijzigt een limiet samen met een reviewer. Dat mag de Product Owner of een developer zijn. |
| Release Manager | Verplicht | Geeft de Go voor productie, per release. Dat mag de Product Owner zijn. |
| [AI-agent](../naslag/begrippen.md#ai-agent) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| Business Analyst | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| Product Manager | Optioneel | Beslist bij een epic of [spike](../naslag/begrippen.md#spike) over go (doorgaan), clarify (meer uitleg vragen) of kill (stoppen). De Product Owner neemt deze rol erbij. |
| UX Designer | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| Tech Lead / Architect | Optioneel | Keurt een technisch ontwerp goed, en een plan bij groot werk. |
| Test Engineer | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een [verse agent](../naslag/begrippen.md#verse-agent) de testblik. |
| QA Engineer | Optioneel | Verbetert de checks en de [kwaliteitspoorten](../naslag/begrippen.md#kwaliteitspoort), via een pull request. |
| Security Engineer | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de [securityreview](../naslag/begrippen.md#securityreview). |
| DevOps Engineer | Optioneel | Zet bij het inrichten één keer de [serverinstellingen](../naslag/begrippen.md#serverinstelling) aan. |
| [SRE](../naslag/begrippen.md#sre) / Operations | Optioneel | Beslist als [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) over een [hotfix](../naslag/begrippen.md#hotfix), alleen bij een hotfix. |
| Technical Writer | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| Belanghebbende | Optioneel | Geeft feedback in de [Cycle Review](../naslag/begrippen.md#cycle-review). |

Meer over elke rol staat in [Rollen en hun taken](../04-rollen.md).

### Als je alleen werkt

Je combineert de rollen Product Owner, Flow lead, developer en Release Manager. Per item beslis je vier keer: doel, ready, plan en pull request. Een CI-check met een verse agent vervangt de review van een ander. Die check moet groen zijn, zonder open bevinding die het werk tegenhoudt. Dat is een zwakkere check dan een tweede persoon.

Jouw Go per release is de check van een mens. De limiet op het totaal van Design tot en met Release is dan 2 items. De review en de retrospective zijn samen één sessie van 30 minuten, om de twee weken. Het bordoverleg wordt het [bordoverzicht](../naslag/begrippen.md#bordoverzicht).

## Vaste momenten in Scrumban

Naast het werk aan de items heeft het team een paar vaste momenten.

| Moment | Wanneer | Hoe lang | Wie |
|---|---|---|---|
| Bordoverleg | Elke werkdag | 15 minuten | Developers, Flow lead en AI-agent |
| [Aanvullen](../naslag/begrippen.md#aanvullen) | Als **Ready** daalt tot het bestelpunt, hooguit één keer per werkdag | 15 minuten | Product Owner, developers en AI-agent |
| Verfijnen | Doorlopend, zolang Refining onder de kolomlimiet is, maximaal 3 rondes per item | geen vergadering | Product Owner, developers en AI-agent |
| Cycle Review | Om de twee weken | 60 minuten | Product Owner, developers, Flow lead, belanghebbenden en AI-agent |
| Retrospective | Direct na de Cycle Review | 45 minuten | Product Owner, developers, Flow lead, Tech Lead en AI-agent |
| Release | Per item of per groep, als **Release** werk bevat | geen vergadering | Release Manager, developer en AI-agent |

Een cyclus is de periode van twee weken tussen twee Cycle Reviews.

## Als een item teruggaat

Niet elk item gaat in één keer door. Deze tabel geldt alleen voor Scrumban. Ze toont per kolom wanneer een item naar een eerdere kolom gaat. De stappen vooruit staan in [Zo gaat een item door Scrumban](#zo-gaat-een-item-door-scrumban).

| Kolom | Terug naar |
|---|---|
| **Ready** | Refining, bij een gat in het item |
| **Design** | Refining, bij een productvraag die een regel verandert |
| **Build** | Design, als het plan botst met het ontwerp. Refining, als het item te groot is. |
| **Review** | Build, bij een wijziging of rode [CI](../naslag/begrippen.md#ci) |
| **Release** | Build, bij een rode check voor de Go |
| **Done** | Geen |

Is de controle na de release rood, dan blijft het item in Release met de vlag "rolled back". Een bevinding na de release wordt een nieuw item in [Backlog](../naslag/begrippen.md#backlog).

## Wie beslist wat in Scrumban

Hier zie je alle besluiten van Scrumban bij elkaar.

| Besluit | Wie | Hoe vaak |
|---|---|---|
| Doel en ready (backlog-deel) | Product Owner | per item |
| Nieuwe items om te verfijnen | Product Owner | per bestelpunt |
| Plan en openen van de pull request | Developer | per item |
| Review van de pull request | Reviewer | per item |
| Go voor productie | Release Manager | per release |
| Wijziging van een limiet | Flow lead, met een reviewer | per cyclus |

## Bug en hotfix in Scrumban

Ook een fout gaat over het bord. Een [bug](../naslag/begrippen.md#bug) en een hotfix volgen elk een eigen weg.

Een bug volgt de gewone weg: Backlog, Refining, Ready, Design en verder. Vind je een bug in een lopend item, dan kiest de developer: in deze [run](../naslag/begrippen.md#run) oplossen of een nieuw item. Lees [Een bug melden](../howto/bug-melden.md).

Een hotfix start met een melding van een gebruiker, via de servicedesk of een andere persoon. Hij herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog.

Een hotfix slaat het backlog-deel en Design over. De incident-eigenaar typt `expedite <key>`, en het item gaat van Backlog naar **Build**. Er loopt maximaal één hotfix tegelijk. De hotfix mag elke kolomlimiet met 1 item overschrijden, en ook de totale limiet met 1 item.

Het bordoverzicht noteert die overschrijding. De review en de Go blijven. Lees [Een hotfix uitbrengen](../howto/hotfix.md). De git-stappen staan in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#scrumban).

## De harde checks van Scrumban

Sommige regels bewaakt een check. Zo'n check houdt een stap tegen als iets niet klopt.

- De check bij het verplaatsen bewaakt de kolomlimieten, het totaal en het besluit van een persoon.
- Een item gaat alleen naar Design met het [label](../naslag/begrippen.md#label) `spec:ready`.
- De agent kan een [vergrendelde test](../naslag/begrippen.md#vergrendelde-test) van een regel niet aanpassen.
- CI controleert de tekst van de pull request.
- De agent mag niet uitrollen.
- Heb je geen [tracker](../naslag/begrippen.md#tracker), dan staat het bord in bestanden in de repository. CI controleert die bestanden.

Lees wat elke check doet in [Harde checks per werkproces](../naslag/harde-checks.md).

## Wat Scrumban anders doet dan de andere werkprocessen

Tot slot zie je waarin Scrumban verschilt van de andere werkprocessen.

- Scrumban heeft een bestelpunt: is Ready bijna leeg, dan kiest de Product Owner nieuwe items om te verfijnen.
- Design en Build zijn twee kolommen, elk met een kolomlimiet.
- Er is ook een limiet op het totaal van Design tot en met Release.
- Er is geen sprint en geen sprintdoel. Het team kiest wel een richting voor de cyclus, maar belooft geen vaste omvang.
- Het woord `commit` kiest in Scrumban items om te verfijnen, niet items om te bouwen.

Bron: het procesbestand en de procesbeschrijving van dit werkproces (20 december 2026). De rollen: het onderzoek naar rollen per werkproces (20 december 2026).

## Lees verder

- [Git in de werkprocessen](../git/overzicht.md)
- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [De overdracht](../03-de-overdracht.md)
- [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#scrumban)
- [Statussen per werkproces en tracker](../naslag/statussen.md)
