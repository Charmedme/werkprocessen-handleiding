---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Scrum met AI
---

# Scrum met AI: werkwijze, rollen en bord

![Een team werkt in een vaste ronde naar één doel. Agents dragen kaarten mee binnen de ronde.](../illustraties/07ScrumAI.png)

> **In het kort**
>
> * Het team werkt in [sprints](../naslag/begrippen.md#sprint) met één sprintdoel. Een sprint duurt 1 week (2 tot 3 mensen) of 2 weken (4 tot 9 mensen).
> * In de [Sprint Planning](../naslag/begrippen.md#sprint-planning) kiezen de [developers](../naslag/begrippen.md#developer) [items](../naslag/begrippen.md#item) uit **Ready**, samen met de [Product Owner](../naslag/begrippen.md#product-owner).
> * Geschikt voor 2 tot 9 mensen met één Product Owner.

Op deze pagina lees je hoe een team met Scrum met AI werkt. Eerst zie je wanneer Scrum met AI bij je past. Daarna lees je hoe het [bord](../naslag/begrippen.md#bord) eruitziet, hoe een item erover gaat en wie wat beslist.

## Wanneer kies je Scrum met AI?

Kies Scrum met AI als:

- Het team wil een vast ritme met één doel per sprint en een review met belanghebbenden. Een belanghebbende is iemand buiten het team die iets van het product wil, zoals een klant.
- Eén persoon kan de Product Owner zijn.
- Het team kan het meeste werk één sprint vooruit plannen.
- Het team heeft minstens 2 mensen, zodat een ander elke [pull request](../naslag/begrippen.md#pull-request) kan goedkeuren.

Kies een ander [werkproces](../naslag/begrippen.md#werkproces) als:

- Het meeste werk komt onverwacht binnen. Kies dan [Kanban](../naslag/begrippen.md#kanban).
- Niemand kan de ene Product Owner zijn.
- Je werkt alleen. Dat mag, maar de [wizard](../naslag/begrippen.md#wizard) waarschuwt en raadt Kanban aan.

## Het bord van Scrum met AI

Past Scrum met AI bij je? Dan werk je op het bord hieronder.

![Het bord van Scrum met AI: negen kolommen in twee delen, met de overdracht tussen Refining en Ready en een voorbeeldkaart per kolom.](../img/scrum-ai-bord.svg "Het bord van Scrum met AI. Kolom 1 tot 3 zijn het backlog-deel, de rest is het ontwikkeldeel van Scrum met AI.")

Dit is het ene bord van een team met Scrum met AI. Het heeft negen kolommen, genummerd van links naar rechts:

- **Kolom 1 tot 3, het backlog-deel**: Backlog, Refining en Ready. Deze kolommen zijn in elk werkproces gelijk.
- **Kolom 4 tot 9, het ontwikkeldeel van Scrum met AI**: Sprint Backlog, In progress, Blocked, In review, Done en Released.

De [overdracht](../naslag/begrippen.md#overdracht) ligt tussen [Refining](../naslag/begrippen.md#refining) en Ready. Daar zegt de Product Owner `ready`: het item is klaar om te bouwen. **[Sprint Backlog](../naslag/begrippen.md#sprint-backlog)** bevat de items van deze sprint.

Elke kaart toont de titel en een paar velden, bijvoorbeeld het type en de developer. Boven elke [kolom](../naslag/begrippen.md#kolom) staan het aantal items en de [kolomlimiet](../naslag/begrippen.md#kolomlimiet). De legenda onder de tekening noemt elk teken. **[Done](../naslag/begrippen.md#done)** betekent in Scrum met AI: samengevoegd. **[Released](../naslag/begrippen.md#released)** betekent: live.

| Kolom van het ontwikkeldeel | Kolomlimiet (startwaarde) | Betekenis |
|---|---|---|
| **Sprint Backlog** | geen | Het item is gekozen voor deze sprint. |
| **In progress** | 3 (het aantal developers). Items in Blocked tellen mee. | De agent ontwerpt en bouwt het item, met het commando `/flow`. |
| **Blocked** | geen eigen limiet (telt mee bij In progress) | Het item wacht op iets buiten het team. |
| **In review** | 3 (aantal [reviewers](../naslag/begrippen.md#reviewer)) | Het item wacht op de review van een andere developer. |
| **Done** | geen | Het item is samengevoegd. |
| **Released** | geen | Het item is live en de [controle na de release](../naslag/begrippen.md#controle-na-de-release) is groen. |

De kolomlimieten zijn startwaarden voor een team van 3. Het team stelt ze bij in de eerste review. Per sprint mag het team één keer een kolomlimiet passeren. Ready heeft geen kolomlimiet en geen [verfijnstop](../naslag/begrippen.md#verfijnstop). De kolommen van het [backlog-deel](../naslag/begrippen.md#backlog-deel) staan in [Het backlog-deel](../02-de-backlog.md). Niet op het bord: **[Removed](../naslag/begrippen.md#removed)**, voor een item dat niet nodig, dubbel of gesplitst is.

## Zo gaat een item door Scrum met AI

Je kent nu de kolommen. Nu volg je één item over het bord.

![Eén item door Scrum met AI na de overdracht, van boven naar beneden.](../img/scrum-ai-item.svg "Eén item door Scrum met AI. Elke zeshoek is een besluit van een mens.")

Het diagram begint in **Ready**. De developers kiezen het item in de Sprint Planning. Daarna beslissen de developer, de reviewer en de Release Manager.

1. In de Sprint Planning kiezen de developers items uit **Ready** voor het sprintdoel. Ze typen `commit <keys>`. Dat is een [beslissingswoord](../naslag/begrippen.md#beslissingswoord), geen git-commit: de developers kiezen deze items voor de sprint. De items gaan naar **Sprint Backlog**.
2. Een developer typt `/flow <key>`. Het item gaat naar **In progress**.
3. De agent maakt een plan. De developer keurt het plan goed met `ok`.
4. De agent bouwt test-first en controleert het resultaat.
5. De developer typt `pr <key>`. Het item gaat naar **In review**.
6. De reviewer keurt de pull request goed en voegt hem samen. Het item gaat naar **Done**.
7. De [Release Manager](../naslag/begrippen.md#release-manager) typt `go <release>`. Dat is de Go: het besluit dat de release naar productie mag. Go is hier geen programmeertaal. Na een groene controle gaat het item naar **Released**.

Na elk besluit zet de [verplaatsstap](../naslag/begrippen.md#verplaatsstap) (gepland) het item in de volgende kolom. Een check controleert of jouw besluit er is.

## Rollen in Scrum met AI

Bij elke stap hoort een rol. De Scrum Guide, de officiële beschrijving van [Scrum](../naslag/begrippen.md#scrum), noemt drie verantwoordelijkheden: de Product Owner, de [Scrum Master](../naslag/begrippen.md#scrum-master) en de developers. De [plugin](../naslag/begrippen.md#plugin) voegt de reviewer, de Release Manager en de [AI-agent](../naslag/begrippen.md#ai-agent) toe.

| Rol | Nodig | Wat de rol doet in Scrum met AI |
|---|---|---|
| Product Owner | Verplicht | Zegt ready, bepaalt de volgorde en beoordeelt het resultaat van de sprint. |
| Developer | Verplicht | Kiest items in de Sprint Planning, start een item, keurt het plan goed en opent de pull request. |
| Reviewer | Verplicht | Keurt de pull request van een andere developer goed. |
| Scrum Master | Verplicht | Leidt de vaste momenten en de [retrospective](../naslag/begrippen.md#retrospective), en pakt blokkades aan. |
| Release Manager | Verplicht | Geeft de Go voor productie, per release. Is ook de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). |
| AI-agent | Verplicht | Bereidt voor, bouwt en controleert. Neemt nooit een besluit. |
| Business Analyst | Optioneel | Bereidt items voor in het backlog-deel. Zonder deze rol doet een agent dat werk en beslist de Product Owner. |
| Product Manager | Optioneel | Beslist bij een [epic](../naslag/begrippen.md#epic) of [spike](../naslag/begrippen.md#spike) over go (doorgaan), clarify (meer uitleg vragen) of kill (stoppen). De Product Owner neemt deze rol erbij. |
| UX Designer | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| Tech Lead / Architect | Optioneel | Keurt een technisch ontwerp goed, alleen bij een architectuursignaal. |
| Test Engineer | Optioneel | Test een risico zelf, als het risico erom vraagt. Anders geeft een [verse agent](../naslag/begrippen.md#verse-agent) de testblik. |
| QA Engineer | Optioneel | Verbetert de checks en de [kwaliteitspoorten](../naslag/begrippen.md#kwaliteitspoort), via een pull request. |
| Security Engineer | Optioneel | Accepteert een open beveiligingsrisico met naam. Een agent doet de [securityreview](../naslag/begrippen.md#securityreview). |
| DevOps Engineer | Optioneel | Zet bij het inrichten één keer de [serverinstellingen](../naslag/begrippen.md#serverinstelling) aan. |
| [SRE](../naslag/begrippen.md#sre) / Operations | Optioneel | Voegt kennis van productie toe. Bij een [incident](../naslag/begrippen.md#incident) beslist de Release Manager. |
| Technical Writer | Optioneel | Beslist wat het project naar gebruikers publiceert. Anders schrijft een agent de tekst. |
| Belanghebbende | Optioneel | Geeft feedback in de [Sprint Review](../naslag/begrippen.md#sprint-review). |

Meer over elke rol staat in [Rollen en hun taken](../04-rollen.md). In Scrum met AI heet de [Flow lead](../naslag/begrippen.md#flow-lead) de Scrum Master.

### Als je alleen werkt

Alleen werken mag, maar de wizard waarschuwt en raadt Kanban aan. Een CI-check met een verse agent vervangt dan de review van een andere persoon. Die check heet "agent-review". Daarna voeg je zelf samen. Dat is een zwakkere check dan een tweede persoon. Jouw Go per release is de check van een mens.

## Vaste momenten in Scrum met AI

Naast het werk aan de items heeft het team een paar vaste momenten.

| Moment | Wanneer | Hoe lang | Wie |
|---|---|---|---|
| Sprint Planning | Eerste dag van de sprint | maximaal 60 minuten per sprintweek | Product Owner, Scrum Master, developers en AI-agent |
| [Daily Scrum](../naslag/begrippen.md#daily-scrum) | Elke werkdag | 15 minuten | Developers en AI-agent |
| [Verfijnen](../naslag/begrippen.md#verfijnen) | Doorlopend, maximaal 3 rondes per item | geen vergadering | Product Owner, developers en AI-agent |
| Sprint Review | Laatste dag, voor de retrospective | maximaal 30 minuten per sprintweek | Product Owner, Scrum Master, developers, belanghebbenden en AI-agent |
| Retrospective | Na de Sprint Review | maximaal 45 minuten per sprintweek | Product Owner, Scrum Master, developers en AI-agent |
| Release | Op elke dag, los van de Sprint Review | geen vergadering | Release Manager, developer en AI-agent |

## Als een item teruggaat

Niet elk item gaat in één keer door. Deze tabel geldt alleen voor Scrum met AI. Ze toont per kolom wanneer een item naar een eerdere kolom gaat. De stappen vooruit staan in [Zo gaat een item door Scrum met AI](#zo-gaat-een-item-door-scrum-met-ai).

| Kolom | Terug naar |
|---|---|
| **Ready** | Refining, bij een gat in het item |
| **Sprint Backlog** | Ready, als de sprint eindigt en het item niet gestart is |
| **In progress** | Blocked, bij een wachttijd buiten het team. Refining met `return`, bij een gat in het item. |
| **Blocked** | Geen. Is de blokkade weg, dan zet de developer het item weer in In progress. |
| **In review** | In progress, bij een wijziging of rode [CI](../naslag/begrippen.md#ci) |
| **Done** | Geen |
| **Released** | Geen |

Is de controle na de release rood, dan blijft het item in Done met het [label](../naslag/begrippen.md#label) "rolled-back". Een bevinding na de release wordt een nieuw item in [Backlog](../naslag/begrippen.md#backlog).

## Wie beslist wat in Scrum met AI

Hier zie je alle besluiten van Scrum met AI bij elkaar.

| Besluit | Wie | Hoe vaak |
|---|---|---|
| Doel en ready (backlog-deel) | Product Owner | per item |
| Sprintdoel en keuze van de items | Developers, met de Product Owner | per sprint |
| Plan en openen van de pull request | Developer | per item |
| Review van de pull request | Reviewer | per item |
| Go voor productie | Release Manager | per release |
| Resultaat van de sprint | Product Owner | per sprint |
| Acties van de retrospective | Scrum Master, met het team | per sprint |

## Bug en hotfix in Scrum met AI

Ook een fout gaat over het bord. Een [bug](../naslag/begrippen.md#bug) en een [hotfix](../naslag/begrippen.md#hotfix) volgen elk een eigen weg.

Een bug volgt de gewone weg: Backlog, Refining, Ready, en in een Sprint Planning naar Sprint Backlog. Vind je een bug tijdens de sprint, dan mag een klaar [bug-item](../naslag/begrippen.md#bug) de sprint in. De Product Owner hoort dat. Lees [Een bug melden](../howto/bug-melden.md).

Een hotfix start met een melding van een gebruiker, via de servicedesk of een andere persoon. Hij herstelt bestaand gedrag en voegt niets nieuws toe. Iets nieuws gaat als normaal item naar de backlog.

Een hotfix slaat het backlog-deel en de Sprint Backlog over.

In Scrum met AI is de Release Manager de incident-eigenaar. Die typt `expedite <key>`, en het item gaat van Backlog naar **In progress**. Er loopt maximaal één hotfix tegelijk, en de hotfix mag de kolomlimiet passeren. De review en de Go blijven. Lees [Een hotfix uitbrengen](../howto/hotfix.md). De git-stappen staan in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#scrum-met-ai).

## De harde checks van Scrum met AI

Sommige regels bewaakt een check. Zo'n check houdt een stap tegen als iets niet klopt.

- De check bij het verplaatsen bewaakt de kolomlimieten bij het starten van een item.
- De [ready-check](../naslag/begrippen.md#ready-check) controleert elk type item.
- De scripts van de [eindcontrole](../naslag/begrippen.md#eindcontrole) en de [vergrendelde tests](../naslag/begrippen.md#vergrendelde-test) moeten slagen.
- De agent mag niet samenvoegen en niet uitrollen.
- De agent controleert elke dag of het bord klopt met de [tracker](../naslag/begrippen.md#tracker).

Lees wat elke check doet in [Harde checks per werkproces](../naslag/harde-checks.md).

## Wat Scrum met AI anders doet dan de andere werkprocessen

Tot slot zie je waarin Scrum met AI verschilt van de andere werkprocessen.

- Alleen dit werkproces heeft vaste sprints met een sprintdoel.
- Alleen dit werkproces heeft **Blocked** als kolom. Kanban, Scrumban en Standaard Agile gebruiken een [vlag](../naslag/begrippen.md#vlag) op de kaart.
- Done en Released zijn twee kolommen: samengevoegd en live.
- Het team legt de planning, de review en de retrospective vast in een verslag. Een andere persoon keurt dat verslag goed in een pull request.

Bron: het procesbestand en de procesbeschrijving van dit werkproces (20 december 2026). De rollen: het onderzoek naar rollen per werkproces (20 december 2026).

## Lees verder

- [Git in de werkprocessen](../git/overzicht.md)
- [Een branch bijwerken](../git/branch-bijwerken.md)
- [Met worktrees parallel werken](../git/worktrees.md)
- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [De overdracht](../03-de-overdracht.md)
- [Bug en hotfix per werkproces](../git/bug-en-hotfix.md#scrum-met-ai)
- [Statussen per werkproces en tracker](../naslag/statussen.md)
