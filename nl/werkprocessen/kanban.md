---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Kanban
---

# Kanban: werkwijze, rollen en bord

![Kaarten stromen van links naar rechts over een bord met limieten. Een persoon pakt een kaart in een lege plek.](../illustraties/06Kanban.png)

> **In het kort**
>
> * Geen [sprints](../naslag/begrippen.md#sprint): het werk stroomt door. Elke [kolom](../naslag/begrippen.md#kolom) van [Next](../naslag/begrippen.md#next) tot en met Ready to release heeft een [kolomlimiet](../naslag/begrippen.md#kolomlimiet).
> * De [Product Owner](../naslag/begrippen.md#product-owner) zet klare [items](../naslag/begrippen.md#item) in **Next**. Een [developer](../naslag/begrippen.md#developer) start een item als er plek is.
> * Geschikt voor 1 tot 9 mensen, ook als je alleen werkt.

Op deze pagina lees je hoe een team met Kanban werkt. Eerst zie je wanneer Kanban bij je past. Daarna lees je hoe het [bord](../naslag/begrippen.md#bord) eruitziet, hoe een item erover gaat en wie wat beslist.

## Wanneer kies je Kanban?

Kies Kanban als:

- Het werk komt steeds binnen en is gemengd: [bugs](../naslag/begrippen.md#bug), [klussen](../naslag/begrippen.md#klus), kleine [features](../naslag/begrippen.md#feature) en [incidenten](../naslag/begrippen.md#incident).
- Het team wil geen vaste [iteraties](../naslag/begrippen.md#iteratie) en wil het werk in uitvoering beperken. Werk in uitvoering zijn de items die gestart zijn en nog niet klaar.
- Je werkt alleen. De [wizard](../naslag/begrippen.md#wizard) raadt Kanban aan voor één persoon.

Kies een ander [werkproces](../naslag/begrippen.md#werkproces) als:

- Je organisatie wil per iteratie een toezegging of een sprintdoel.
- Het team wil het werk in uitvoering niet beperken.
- Het meeste werk is één grote feature met een vaste omvang en datum.

## Het bord van Kanban

Past Kanban bij je? Dan werk je op het bord hieronder.

![Het bord van Kanban: acht kolommen in twee delen, met de overdracht tussen Refining en Ready en een voorbeeldkaart per kolom.](../img/kanban-bord.svg "Het bord van Kanban. Kolom 1 tot 3 zijn het backlog-deel, de rest is het ontwikkeldeel van Kanban.")

Dit is het ene bord van een Kanban-team. Het heeft acht kolommen, genummerd van links naar rechts:

- **Kolom 1 tot 3, het backlog-deel**: Backlog, Refining en Ready. Deze kolommen zijn in elk werkproces gelijk.
- **Kolom 4 tot 8, het ontwikkeldeel van Kanban**: Next, In progress, In review, Ready to release en Done.

De [overdracht](../naslag/begrippen.md#overdracht) ligt tussen [Refining](../naslag/begrippen.md#refining) en Ready. Daar zegt de Product Owner `ready`: het item is klaar om te bouwen. In **Next** belooft het team het werk. Daar start de [doorlooptijd](../naslag/begrippen.md#doorlooptijd).

Elke kaart toont de titel en een paar velden, bijvoorbeeld het type, de developer en een [vlag](../naslag/begrippen.md#vlag) zoals Geblokkeerd. Geblokkeerd is een vlag op de kaart, geen kolom. Boven elke kolom staan het aantal items en de kolomlimiet. De legenda onder de tekening noemt elk teken. [Done](../naslag/begrippen.md#done) betekent in Kanban: live, met een groene [controle na de release](../naslag/begrippen.md#controle-na-de-release).

| Kolom van het ontwikkeldeel | Kolomlimiet (startwaarde) | Betekenis |
|---|---|---|
| **Next** | 3 (aantal developers) | Het item is door het team beloofd. De Product Owner zet het hier bij het [aanvullen](../naslag/begrippen.md#aanvullen). |
| **In progress** | 4 (aantal developers plus 1) | De agent ontwerpt en bouwt het item, met het commando `/flow`. |
| **In review** | 2 | Het item wacht op de review van een andere developer. |
| **Ready to release** | 2 | Het item is samengevoegd en wacht op de Go: het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat het item naar productie mag. Go is hier geen programmeertaal. |
| **Done** | geen | Het item is live en de controle na de release is groen. |

De kolomlimieten zijn startwaarden voor een team van 3. Het team stelt ze bij in de eerste [flowreview](../naslag/begrippen.md#flowreview). Ready heeft geen kolomlimiet, wel een verfijnstop van 3 items: daarboven start er geen nieuw verfijnwerk. De kolommen van het [backlog-deel](../naslag/begrippen.md#backlog-deel) staan in [Het backlog-deel](../02-de-backlog.md). Niet op het bord: **[Removed](../naslag/begrippen.md#removed)**, voor een item dat niet nodig, dubbel of gesplitst is.

## Zo gaat een item door Kanban

Je kent nu de kolommen. Nu volg je één item over het bord.

![Eén item door Kanban na de overdracht, van boven naar beneden.](../img/kanban-item.svg "Eén item door Kanban. Elke zeshoek is een besluit van een mens.")

Het diagram begint in **Ready**. De Product Owner zet het item in **Next**. Daarna beslissen de developer, de reviewer en de Release Manager.

1. Bij het aanvullen typt de Product Owner `commit <keys>`. Dat is een [beslissingswoord](../naslag/begrippen.md#beslissingswoord), geen git-commit: de Product Owner belooft deze items aan het team. De items gaan van **Ready** naar **Next**. De check controleert de kolomlimiet van Next en draait de [ready-check](../naslag/begrippen.md#ready-check) opnieuw.
2. Een developer met plek typt `/flow <key>`. Het item gaat naar **In progress**. De check controleert de kolomlimiet.
3. De agent stelt technische vragen en maakt een plan. De developer keurt het plan goed met `ok`.
4. De agent bouwt test-first en controleert het resultaat.
5. De developer leest het verslag en typt `pr <key>`. Het item gaat naar **In review**.
6. De [reviewer](../naslag/begrippen.md#reviewer) keurt de [pull request](../naslag/begrippen.md#pull-request) goed en voegt hem samen. Het item gaat naar **Ready to release**.
7. De Release Manager leest het [releaseverslag](../naslag/begrippen.md#releaseverslag) en typt `go <key>`. Na een groene controle gaat het item naar **Done**.

Na elk besluit zet de [verplaatsstap](../naslag/begrippen.md#verplaatsstap) (gepland) het item in de volgende kolom. Een check controleert of jouw besluit er is.

## Rollen in Kanban

Bij elke stap hoort een rol. Kanban zelf eist geen enkele rol. De rollen hieronder zijn verplicht in deze opzet van de [plugin](../naslag/begrippen.md#plugin), niet in Kanban zelf.

| Rol | Nodig | Wat de rol doet in Kanban |
|---|---|---|
| Product Owner | Verplicht | Zegt ready, bepaalt de volgorde en zet items in Next. Kanban noemt deze rol Service Request Manager. |
| Developer | Verplicht | Start een item, keurt het plan goed en opent de pull request. |
| Reviewer | Verplicht | Keurt de pull request van een andere developer goed en voegt hem samen. |
| [Flow lead](../naslag/begrippen.md#flow-lead) | Verplicht | Leidt het Kanban-overleg en de flowreview, en pakt blokkades aan. Dat mag een developer zijn. |
| Release Manager | Verplicht | Geeft de Go voor productie, per release. Dat mag de Product Owner zijn. |
| [AI-agent](../naslag/begrippen.md#ai-agent) | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| Business Analyst | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| Product Manager | Optioneel | Beslist bij een [epic](../naslag/begrippen.md#epic) of [spike](../naslag/begrippen.md#spike) over go (doorgaan), clarify (meer uitleg vragen) of kill (stoppen). De Product Owner neemt deze rol erbij. |
| UX Designer | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| Tech Lead / Architect | Optioneel | Keurt een technisch ontwerp goed, alleen bij een ontwerpbesluit. |
| Test Engineer | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een [verse agent](../naslag/begrippen.md#verse-agent) de testblik. |
| QA Engineer | Optioneel | Verbetert de checks en de [kwaliteitspoorten](../naslag/begrippen.md#kwaliteitspoort), via een pull request. |
| Security Engineer | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de [securityreview](../naslag/begrippen.md#securityreview). |
| DevOps Engineer | Optioneel | Zet bij het inrichten één keer de [serverinstellingen](../naslag/begrippen.md#serverinstelling) aan. |
| [SRE](../naslag/begrippen.md#sre) / Operations | Optioneel | Beslist als [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar) over een [hotfix](../naslag/begrippen.md#hotfix), alleen bij een incident. |
| Technical Writer | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |

Andere rollen zijn in Kanban niet nodig en staan hier niet. Meer over elke rol staat in [Rollen en hun taken](../04-rollen.md).

### Als je alleen werkt

Je combineert alle rollen. Per item beslis je vier keer: doel, ready, plan en pull request. Een CI-check met een verse agent (de check "agent-review") vervangt de review van een andere persoon. Daarna voeg je zelf samen.

Dat is een zwakkere check dan een tweede persoon. Jouw Go per release is de check van een mens. Het Kanban-overleg wordt het [bordoverzicht](../naslag/begrippen.md#bordoverzicht) aan het begin van je [sessie](../naslag/begrippen.md#sessie).

## Vaste momenten in Kanban

Naast het werk aan de items heeft het team een paar vaste momenten.

| Moment | Wanneer | Hoe lang | Wie |
|---|---|---|---|
| Kanban-overleg | Elke werkdag | 15 minuten | Flow lead, developers en AI-agent |
| Aanvullen | Elke week, en als **Next** minder dan half vol is | 30 minuten | Product Owner, developers en AI-agent |
| Flowreview | Om de twee weken | 60 minuten | Product Owner, Flow lead, developers en AI-agent |
| Release plannen | Als **Ready to release** vol is, of als een vaste datum nadert | geen vergadering | Release Manager, developer en AI-agent |

## Als een item teruggaat

Niet elk item gaat in één keer door. Deze tabel geldt alleen voor Kanban. Ze toont per kolom wanneer een item naar een eerdere kolom gaat. De stappen vooruit staan in [Zo gaat een item door Kanban](#zo-gaat-een-item-door-kanban).

| Kolom | Terug naar |
|---|---|
| **Ready** | Refining, bij een gat in het item |
| **Next** | Geen |
| **In progress** | Refining met `return`, of Next met `putback` |
| **In review** | In progress, bij een wijziging of rode [CI](../naslag/begrippen.md#ci) |
| **Ready to release** | Geen |
| **Done** | Geen |

Is de controle na de release rood, dan blijft het item in Ready to release met de vlag "rolled back". Een bevinding na de release wordt een nieuw item in [Backlog](../naslag/begrippen.md#backlog).

## Wie beslist wat in Kanban

Hier zie je alle besluiten van Kanban bij elkaar.

| Besluit | Wie | Hoe vaak |
|---|---|---|
| Doel en ready (backlog-deel) | Product Owner | per item |
| Items voor Next | Product Owner | per aanvulmoment |
| Plan en openen van de pull request | Developer | per item |
| Review van de pull request | Reviewer | per item |
| Go voor productie | Release Manager | per release |
| Voorrang voor een incident | Incident-eigenaar | per incident |

## Bug en hotfix in Kanban

Ook een fout gaat over het bord. Een bug en een hotfix volgen elk een eigen weg.

Een bug volgt de gewone weg: Backlog, Refining, Ready, Next en verder. Lees [Een bug melden](../howto/bug-melden.md).

Een hotfix start met een melding van een gebruiker, via de servicedesk of een andere persoon. Hij herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog.

Een hotfix slaat het backlog-deel over. De incident-eigenaar typt `expedite <key>`, en het item gaat van Backlog naar **In progress**. Er loopt maximaal één hotfix tegelijk, en de hotfix mag de kolomlimiet passeren. De review en de Go blijven. Lees [Een hotfix uitbrengen](../howto/hotfix.md). De git-stappen staan in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#kanban).

## De harde checks van Kanban

Sommige regels bewaakt een check. Zo'n check houdt een stap tegen als iets niet klopt.

- De check bij het verplaatsen weigert een stap als de kolom vol is. Hij weigert ook een stap zonder besluit van een persoon.
- Een [hook](../naslag/begrippen.md#hook) schrijft elk beslissingswoord in het [logboek van besluiten](../naslag/begrippen.md#logboek-van-besluiten).
- De agent mag niet samenvoegen en niet uitrollen. Wil de agent een commando draaien dat uitrolt, dan vraagt [Claude Code](../naslag/begrippen.md#claude-code) altijd eerst toestemming aan een persoon.
- De agent kan een [vergrendelde test](../naslag/begrippen.md#vergrendelde-test) van een regel niet aanpassen.
- CI controleert de [procesbestanden](../naslag/begrippen.md#procesbestand).
- Bij het begin van een sessie zie je het bordoverzicht.

Lees wat elke check doet in [Harde checks per werkproces](../naslag/harde-checks.md).

## Wat Kanban anders doet dan de andere werkprocessen

Tot slot zie je waarin Kanban verschilt van de andere werkprocessen.

- Kanban is het enige werkproces met de kolom **Next**: daar ligt de belofte, los van de overdracht.
- Kanban heeft geen sprints, geen iteraties en geen vaste functietitels.
- Je mag een gestart item terugzetten naar Next met `putback <key>`.
- Kanban heeft vier [klassen van service](../naslag/begrippen.md#klasse-van-service): [expedite](../naslag/begrippen.md#expedite), vaste datum, standaard en niet-tastbaar werk (intangible).

Bron: het procesbestand en de procesbeschrijving van dit werkproces (20 december 2026). De rollen: het onderzoek naar rollen per werkproces (20 december 2026).

## Lees verder

- [Git in de werkprocessen](../git/overzicht.md)
- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [De overdracht](../03-de-overdracht.md)
- [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#kanban)
- [Statussen per werkproces en tracker](../naslag/statussen.md)
