---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-24
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Begrippen
---

# Begrippenlijst

> **In het kort**
>
> * Eén woord voor één ding, in de hele handleiding. Bij een begrip staat soms "Niet gebruiken": die woorden vermijden we.
> * Woorden van de tracker houden we zoals de tracker ze noemt. Namen van rollen en kolommen staan in het Engels, zoals op je bord.

Kom je in deze handleiding een woord tegen dat je niet kent? Zoek het dan hier op: de begrippen staan op alfabet, ook die van git. Elk begrip heeft een eigen link: `naslag/begrippen.md#<begrip>`, bijvoorbeeld [Go](#go) of [Kolomlimiet](#kolomlimiet). Spring naar een letter. A tot en met L: [A](#aanvrager) · [B](#backlog) · [C](#check-1) · [D](#daily-scrum) · [E](#eindcontrole) · [F](#fase) · [G](#geblokkeerd) · [H](#harde-check) · [I](#incident) · [K](#kaart) · [L](#label). M tot en met Z: [M](#main) · [N](#next) · [O](#ontwikkeldeel) · [P](#pipeline) · [R](#ready) · [S](#scrum) · [T](#tag) · [U](#uitvoerende-engineer) · [V](#vangrails) · [W](#weg-terug) · [Z](#zachte-check).

## Alle begrippen

### Aanvrager
In het autonome proces: de persoon die een verzoek doet en de intake goedkeurt. Vaak is dat de Product Owner.

### Aanvullen
In Kanban: het moment waarop de Product Owner items uit Ready in Next zet, met `commit <keys>`. In Scrumban: het moment waarop Ready daalt tot het [bestelpunt](#bestelpunt). De Product Owner kiest dan nieuwe items om te verfijnen.

### Acceptatiecriterium
Een regel die zegt wanneer het item klaar is. Een item heeft er maximaal 8.

### AI-agent
Een [sessie](#sessie) van [Claude Code](#claude-code) of een sub-agent. Een agent bereidt voor, voert uit en controleert. Een agent neemt nooit een besluit. In de beelden is het teken van de agent een kleine robot. Lees [AI-agent](../rollen/ai-agent.md). Niet gebruiken: bot (behalve de bot van het autonome proces).

### Autonomie-review
In het autonome proces: een vast moment waarop de proceseigenaar kijkt of het werkproces nog veilig werkt. Dat gebeurt na een rollback, een no-go, te veel mislukte releases of 20 items in Done. Het gebeurt ook minstens elke maand. De proceseigenaar stelt dan de regels en de limieten bij.

### Backlog
De eerste kolom van het bord. Het item is een verzoek waar nu niemand aan werkt. Weghalen kost niets.

### Backlog-deel
De eerste drie kolommen van het bord: Backlog, Refining en Ready. Dit deel is in elk werkproces gelijk. Lees [Het backlog-deel](../02-de-backlog.md). Niet gebruiken: het begin van elk bord.

### Behaviour spec
De regels en voorbeelden van een story of bug, in een vaste vorm. De woorden zijn Given (de beginsituatie), When (de handeling) en Then (het verwachte resultaat).

### Beslismoment
Een moment waarop een persoon met naam beslist. De persoon ziet een korte samenvatting en antwoordt met één woord.

### Beslissingswoord
Het ene woord waarmee een persoon beslist, bijvoorbeeld `ok`, `ready <key>` of `go <key>`. De woorden zijn Engels en in elk werkproces gelijk. Alle woorden staan in [Beslissingswoorden](beslissingswoorden.md).

### Bestandsmodus
Werken zonder tracker: elk item is een bestand in `docs/backlog/`.

### Bestelpunt
In Scrumban: het aantal items in Ready waarbij de Product Owner nieuwe items laat verfijnen.

### Bewaakt bestand
Een bestand dat een agent alleen met toestemming mag aanpassen, bijvoorbeeld een instelling of een workflow. Claude Code vraagt dan altijd eerst. Op de server noemt het bestand `CODEOWNERS` wie zo'n bestand goedkeurt.

### Bezorg-agent
De agent die in het autonome proces een item bouwt, zonder toezicht.

### Bord
Het ene bord van je team. Het bord heeft kolommen van links naar rechts, met een kaart per item. Het staat in de tracker of in de bestanden. Niet gebruiken: het bord voor de tekening of voor het bordoverzicht.

### Bordoverzicht
Een kort overzicht van het bord dat de agent toont aan het begin van een sessie. Niet gebruiken: het bord.

### Bot-account
Het eigen account van de agent op de git-server. In het autonome proces pusht alleen dit account.

### Branch
Een eigen tak in git voor één item. De naam is `<type>/<key>-<slug>`, bijvoorbeeld `fix/SHOP-20-btw-korting`.

### Branchbeveiliging
Een regel op de git-server die een branch beschermt, bijvoorbeeld main. Een merge kan dan alleen na een review door een ander. Lees [Harde checks aanzetten](../howto/harde-checks-aanzetten.md).

### Bug
Een item voor een fout in bestaand gedrag. Het item noemt de regel die de fout breekt, wat er nu gebeurt en wat er moet gebeuren. Het noemt ook wat niet mag veranderen. Lees [Een bug melden](../howto/bug-melden.md).

### Check 1
In het autonome proces, bij een hotfix: de [Release Manager](#release-manager) keurt het onderzoek van de agent goed op de git-server. Dat kan elke persoon zijn, bijvoorbeeld een engineer. Check 2 is de Go, van dezelfde Release Manager. Lees [Een hotfix uitbrengen](../howto/hotfix.md#wie-keurt-het-onderzoek-goed).

### Cherry-pick
In git: een kopie van één commit als nieuwe commit op een andere branch. Met `-x` staat de id van het origineel in de boodschap. Niet gebruiken: backport (als werkwoord).

### CI
Continuous integration: de git-server draait bij elke push en pull request de checks en de tests.

### CI-job
Een taak die de git-server bij elke push of pull request draait, bijvoorbeeld de tests.

### Claude Code
Het programma waarin je met de AI-agent werkt, in de terminal of in je editor. Je typt er je verzoeken en de commando's van deze handleiding. Een [plugin](#plugin) voegt commando's toe.

### Code-eigenaar
Een persoon die een wijziging in bepaalde bestanden moet goedkeuren. Het bestand `CODEOWNERS` op de git-server noemt die personen en hun bestanden.

### Commando
Wat je typt om een programma iets te laten doen. Voorbeelden: het slash-commando `/flow`, of `gh` in de terminal. Niet gebruiken: opdracht.

### Commit
In git: een vastgelegde stand van de code, met een id en een boodschap. Let op: het beslissingswoord `commit <keys>` is geen git-commit. Met dat woord zetten de Product Owner en de developers items in Next, de sprint of de iteratie. In Scrumban start het woord het verfijnen van de items.

### Controle na de release
Een automatische test die na de release kijkt of de live versie werkt. Is de controle groen, dan gaat het item naar Done. In Scrum met AI gaat het dan naar Released. Is de controle rood, dan volgt een rollback.

### Cycle Review
In Scrumban: een overleg van 60 minuten, om de twee weken. Het team kijkt naar de releases, de cijfers van het werk en de open leerpunten. Daarna kiest het de richting voor de volgende [cyclus](#cyclus).

### Cyclus
In Scrumban: de periode van twee weken tussen twee Cycle Reviews. Een cyclus is geen sprint: het team belooft geen vaste hoeveelheid werk.

### Daily Scrum
In Scrum met AI: een overleg van 15 minuten op elke werkdag, met de developers en de agent.

### Definition of Done
De lijst met afspraken die een item moet halen voordat het klaar is. Elk werkproces heeft een standaardlijst. Het team mag punten toevoegen. Werk dat de lijst niet haalt, gaat niet live. Wat de kolom Done betekent, verschilt per werkproces: lees [Done](#done).

### Definition of Ready
De afspraak wanneer een item klaar is om te bouwen. In deze handleiding is dat de checklist van de overdracht. De ready-check controleert die checklist. Lees [Wat er moet kloppen voor ready](../03-de-overdracht.md#wat-er-moet-kloppen-voor-ready).

### Developer
De persoon die een item bouwt met de agent. Lees [Developer](../rollen/developer.md). Niet gebruiken: engineer (als los woord), teamlid, member.

### Done
De laatste kolom van het bord. Wat Done betekent, verschilt per werkproces. In [Kanban](../werkprocessen/kanban.md) en [Scrumban](../werkprocessen/scrumban.md): live, in Kanban met een groene controle na de release. In [Scrum met AI](../werkprocessen/scrum-ai.md): samengevoegd en elke check van de Definition of Done groen, daarna volgt Released (live). In [Standaard Agile](../werkprocessen/agile.md): live, na de kolom Merged (samengevoegd). In [Autonoom](../werkprocessen/autonoom.md): live en samengevoegd.

### Doorlooptijd
De tijd van start tot klaar. Het startpunt verschilt per werkproces.

### Doorvoer
Het aantal items dat in een periode klaar komt, bijvoorbeeld per week. Lees [Metrieken per werkproces](metrieken.md).

### DORA
Een onderzoeksprogramma naar het werk van softwareteams: DevOps Research and Assessment.

### Drie blikken
De drie manieren waarop het team naar een item kijkt bij het verfijnen: de productblik, de ontwikkelblik en de testblik. Niet gebruiken: amigos, three amigos.

### Eindcontrole
Het laatste moment van de bouw, vlak voor de pull request. De scripts van de eindcontrole kijken of alle stappen van de bouw klaar zijn en of geen [vergrendelde test](#vergrendelde-test) veranderd is. Daarna leest de developer het [eindverslag](#eindverslag) en typt `pr <key>`.

### Eindverslag
Het verslag van de agent aan het einde van de bouw. Het toont de tests, de verborgen tests en de review van een verse agent. De tekst komt in de pull request.

### Epic
Het grootste item: een groot doel met features of stories eronder. Een epic gaat zelf niet door de overdracht. Elk kind-item gaat apart.

### Expedite
Voorrang voor een hotfix. Alleen de incident-eigenaar geeft die voorrang, met `expedite <key>`.

### Fase
Een deel van de weg van een verzoek in het commando `/flow`. De fasen hebben Engelse namen: Intake, Know, Story, Design, Build, Verify, Release en Learn. Lees [Hoe de stappen in fasen vallen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen).

### Fast-forward
In git: samenvoegen zonder nieuwe commit. De naam van de branch schuift op naar de laatste commit. Dit kan alleen als de branch niet is afgeweken.

### Feature
Een ouder-item met een eigen doel en een paar stories eronder. Een feature gaat zelf niet door de overdracht. Elk kind-item gaat apart.

### Feature flag
Een schakelaar die een functie in productie aan of uit zet, zonder nieuwe release. Niet verwarren met een vlag op een kaart.

### Flow lead
De rol die het proces werkend houdt. In Scrum met AI heet deze rol Scrum Master, in Kanban Service Delivery Manager. Lees [Flow lead / Scrum Master](../rollen/flow-lead.md).

### Flowbestand
Het bestand `docs/flow/<slug>.md` met het verzoek, de antwoorden over het doel, de feiten en een logboek van de stappen.

### Flowreview
In Kanban: een overleg van 60 minuten, om de twee weken. Het team kijkt hoe het werk loopt en stelt de kolomlimieten bij.

### Force push
In git: een push die de branch op de server vervangt. Daarbij kunnen commits verloren gaan. De agent doet dit nooit. Niet gebruiken: geforceerde push.

### Fork
In git: een repository die start als kopie van een andere repository, de upstream.

### Geblokkeerd
Een vlag op de kaart: het item wacht op iets buiten het team. Alleen Scrum met AI heeft er een kolom voor: Blocked. Niet gebruiken: blocked (als vlag).

### Git flow
Een git-werkwijze met twee vaste branches, main en develop, en eigen branches voor features, releases en hotfixes.

### Git-werkwijze
De afspraak over branches: welke er altijd zijn, waar een nieuwe start en hoe een release ontstaat. Voorbeelden: trunk-based, GitHub flow. Niet gebruiken: branchstrategie, git-methode.

### GitHub flow
Een git-werkwijze: elke wijziging krijgt een korte branch van main en een pull request terug naar main.

### Go
Het besluit van de Release Manager dat een wijziging naar productie mag. De Release Manager typt `go <key>` of `go <release>`, of keurt goed op de git-server. Het tegendeel is een no-go. Go is hier geen programmeertaal.

### Harde check
Een check die een stap tegenhoudt. In de wizard kies je per groep checks `on`, `warn` of `off`. Met `on` houdt de check de stap tegen. Met `warn` meldt de check alleen. Met `off` staat de check uit. Lees [Harde checks](harde-checks.md).

### Hook
Een script dat Claude Code op een vast moment draait, bijvoorbeeld voor een commando.

### Hotfix
Een fix voor een fout die productie nu schaadt. Een hotfix herstelt bestaand gedrag en voegt niets nieuws toe. Lees [Een hotfix uitbrengen](../howto/hotfix.md).

### Incident
Een fout in productie die gebruikers nu schaadt. De incident-eigenaar beslist wat er gebeurt. Vaak volgt een hotfix.

### Incident-eigenaar
De persoon die bij een incident in productie beslist, bijvoorbeeld over `expedite`. Vaak is dat de persoon van de SRE-rol of de Release Manager.

### Intake
De eerste stap van een verzoek. De agent noteert het verzoek, en de persoon bevestigt het doel. In het autonome proces is de intake groter. De aanvrager geeft dan in één zitting het doel, de grenzen, de antwoorden en `ready <key>`. Daarna keurt de aanvrager de intake-pull request goed.

### Integratiemethode
De manier waarop werk van een branch op een andere branch komt. Deze handleiding noemt er zes: squash, merge commit, rebase-and-merge, fast-forward, cherry-pick en revert. Niet gebruiken: merge-strategie.

### Item
Eén stuk werk: story, bug, klus (chore), spike, feature of epic. Een feature of epic is een ouder-item met kleinere kind-items eronder. Elk item heeft een key.

### Iteratie
In Standaard Agile: een vaste periode van 1 week (1 tot 3 mensen) of 2 weken (4 tot 9 mensen). In de iteratieplanning kiezen de developers de items. Een iteratie lijkt op een sprint.

### Kaart
Een item zoals het op het bord staat.

### Kanban
Een manier van werken zonder sprints. Het werk stroomt over het bord, en een kolom neemt niet meer items aan dan zijn [kolomlimiet](#kolomlimiet). Kanban is ook de naam van een werkproces in deze handleiding: lees [Kanban](../werkprocessen/kanban.md).

### Key
De vaste code van een item in de tracker, bijvoorbeeld `SHOP-12`. Je zet de key achter een beslissingswoord, zoals `ready SHOP-12`. Een key is geen git-commit, en ook geen sleutel of wachtwoord.

### Kind-item
Een kleiner item onder een feature of epic, bijvoorbeeld een story. Het kind-item heeft een link naar zijn ouder-item. Elk kind-item gaat apart door de overdracht.

### Klasse van service
Hoe dringend een item is: expedite, vaste datum, standaard of niet-tastbaar werk (intangible). Kort: klasse. De standaard is "standard".

### Klus
Een item voor werk zonder nieuw gedrag, bijvoorbeeld een upgrade of het opruimen van code. Een klus krijgt geen Behaviour spec, maar een tabel met checks. In het Engels: chore. Niet gebruiken: taak (voor een klus).

### Kolom
Een stap op het bord. Elk item staat in één kolom. In de tracker heet dat de status. Lees [Statussen per werkproces en tracker](statussen.md).

### Kolomlimiet
Het maximum aantal items in een kolom. Een volle kolom neemt geen nieuw item aan. Is er ruimte onder de limiet, dan is er een plek vrij. In het Engels: WIP limit. Ready heeft geen kolomlimiet: lees [Verfijnstop](#verfijnstop). Niet gebruiken: WIP-limiet, limiet van Ready.

### Kwaliteitspoort
Een harde check in CI die een wijziging alleen doorlaat als die goed genoeg is. Een voorbeeld: alle tests moeten slagen. De QA Engineer verbetert de kwaliteitspoorten.

### Label
Een woord op een item in de tracker. De agent gebruikt er twee: `spec:draft` (nog niet goedgekeurd) en `spec:ready` (goedgekeurd bij de overdracht). In git heet zo'n vaste naam geen label, maar een tag.

### Lint-check
Een check die code of tekst controleert op vaste regels voor vorm en stijl.

### Logboek van besluiten
Het bestand `.work-process/decisions.jsonl`. Een hook schrijft daarin elk beslissingswoord. Niet gebruiken: decision log.

### Main
De hoofdbranch van de repository. Op main komt werk via een pull request. Niet gebruiken: master.

### Merge commit
In git: een commit met twee ouders. Dat zijn de vorige commit van de doelbranch en de laatste commit van de branch. Niet gebruiken: samenvoegcommit.

### Mutatiecheck
De agent verandert de code expres. Faalt een test dan niet, dan test die test te weinig.

### Next
In Kanban: de eerste kolom na Ready. Hier staan de items die het team beloofde. De Product Owner zet een item hier bij het aanvullen, met `commit <keys>`. Is er plek, dan start een developer een item uit Next.

### No-go
Het besluit van de Release Manager dat een wijziging niet naar productie gaat. De Release Manager typt `no-go <reden>`.

### Noodstop
In het autonome proces: een schakelaar die het werkproces uitzet. Elke autonome workflow leest eerst de noodstop. Alleen een beheerder zet hem om. De proceseigenaar bepaalt de regels voor de noodstop.

### Ontwikkeldeel
De kolommen na Ready. Dit deel verschilt per werkproces. Niet gebruiken: jouw proces (als kolomnaam).

### Oppakken
Het moment dat het team een klaar item start. Elk werkproces doet dat op zijn eigen manier.

### Ouder-item
Een feature of epic met kleinere kind-items eronder. Zolang de kind-items in de bouw zijn, staat het ouder-item in Scrumban in In delivery. In Autonoom staat het dan in Tracking.

### Overdracht
De stap van Refining naar Ready, na `ready <key>` van de Product Owner. Lees [De overdracht](../03-de-overdracht.md).

### Pipeline
De reeks automatische stappen die een wijziging bouwt, test en in productie zet.

### Plugin
Een uitbreiding van Claude Code, met bijvoorbeeld commando's, skills, agents en hooks. Je installeert een plugin uit een marketplace: een lijst met plugins. Lees [Wat je nodig hebt](../06-eerste-item.md#wat-je-nodig-hebt).

### Postmortem
Een verslag na een incident, met de tijdlijn en de acties. Elke actie wordt een nieuw item.

### Procesbestand
Het bestand `.claude/process.json` in je project. De wizard schrijft het. Het noemt het werkproces, de mensen, de kolommen, de limieten en de checks. Elke rol heeft er een korte naam, zoals `po` of `dev`. CI controleert de procesbestanden: dit bestand en `.claude/rules/delivery.md`.

### Proceseigenaar
In het autonome proces: de persoon die de regels, de grenzen en de noodstop bepaalt. Dat is de Tech Lead / Architect. Bouwt werk dat niet zonder toezicht kan.

### Product Owner
De rol die beslist wat het team bouwt en in welke volgorde. De Product Owner zegt `ready <key>` bij de overdracht. Kanban noemt de rol Service Request Manager, het autonome proces de aanvrager. Lees [Product Owner](../rollen/product-owner.md).

### Pull
In het autonome proces: de proceseigenaar pakt met `pull <key>` zelf een item op dat niet zonder toezicht kan. Niet verwarren met een pull request.

### Pull request
Een voorstel om de code van een branch samen te voegen met main. Een andere persoon keurt het goed.

### Ready
De derde kolom van het bord. Het item is goedgekeurd en klaar om te bouwen. Niemand is ermee begonnen. Het item komt hier na het beslissingswoord `ready <key>` van de Product Owner.

### Ready-check
Het script dat de checklist van de overdracht controleert.

### Rebase
In git: de commits van een branch opnieuw neerzetten op een nieuwe basis. Dat geeft nieuwe commits met nieuwe ids.

### Rebase-and-merge
Een integratiemethode op GitHub: elke commit van de branch komt als nieuwe commit op main, zonder merge commit.

### Refining
De tweede kolom van het bord. Hier verfijnt de agent het item: het krijgt feiten, tekst en antwoorden. De Product Owner is de eigenaar van de kolom.

### Release Flow
De git-werkwijze van Microsoft: al het werk gaat naar main, en elke release krijgt een releasebranch.

### Release Manager
De rol die beslist wanneer werk live gaat, met go, no-go of rollback. In het autonome proces keurt de Release Manager bij een hotfix ook het onderzoek goed (check 1). De rol kan elke persoon hebben, bijvoorbeeld een engineer. Lees [Release Manager](../rollen/release-manager.md).

### Releasebranch
Een branch voor één versie die in productie staat. De naam is `release/<tag in productie>`. Niet gebruiken: onderhoudsbranch.

### Released
In Scrum met AI: de kolom na Done. Het item is live en de controle na de release is groen.

### Releaseverslag
Het verslag dat de agent voor de Go maakt, in `docs/releases/`. Het noemt de items, de notities, de stappen om terug te draaien en de controle na de release.

### Removed
De uitgang voor een item dat niet nodig, dubbel, gesplitst of teruggedraaid is. Removed is geen kolom op het bord. Een persoon zet een item hier met `remove <key> <reden>`.

### Retrospective
Een vast moment waarop het team kijkt hoe het werk ging en één ding verbetert. Kort: retro.

### Revert
In git: een nieuwe commit die een eerdere commit ongedaan maakt. De geschiedenis blijft staan.

### Review-agent
De agent die in het autonome proces het werk van de bezorg-agent controleert, met een verse blik.

### Reviewer
Een andere developer die de pull request controleert en goedkeurt. De reviewer is nooit de maker van de pull request.

### Risicoklasse
Hoe groot het risico van een item is. De Security Engineer zet de risicoklasse op het item. In het autonome proces is een item met een hoge risicoklasse niet geschikt voor werk zonder toezicht.

### Rollback
Productie terugzetten op de vorige versie, de vorige tag. Een persoon of de pipeline doet dit, nooit de agent. Niet gebruiken: terugrol.

### Rollen
Een rol is een taak met eigen besluiten, en één persoon kan meer rollen hebben. Voor het product: [Product Owner](../rollen/product-owner.md), [Business Analyst](../rollen/business-analyst.md) en [UX Designer](../rollen/ux-designer.md). Voor de bouw: [Developer](../rollen/developer.md), [Tech Lead / Architect](../rollen/tech-lead.md), [Test Engineer](../rollen/test-engineer.md), [QA Engineer](../rollen/qa-engineer.md) en [Security Engineer](../rollen/security-engineer.md). Voor de release en de dienst: [DevOps Engineer](../rollen/devops-engineer.md), [Release Manager](../rollen/release-manager.md) en [SRE / Operations](../rollen/sre.md). Voor het proces, de tekst en het werk van de agent: [Flow lead / Scrum Master](../rollen/flow-lead.md), [Technical Writer](../rollen/technical-writer.md) en [AI-agent](../rollen/ai-agent.md). Wat elke rol doet, lees je in [Rollen en hun taken](../04-rollen.md).

### Route
De weg die een verzoek volgt. De route hangt af van het type item: story, bug, klus (chore), spike, feature, epic of hotfix. De agent stelt de route voor, de Product Owner bevestigt hem. Bij de overdracht is de route story, bug, klus of spike.

### Run
Eén werkgang van de agent aan één item, van plan tot eindverslag. De agent houdt daarvan een werkverslag bij: `run.md` in `docs/work/`. Een run van CI is iets anders: één keer dat de checks draaien.

### Scrum
Een bekende manier van werken in sprints, met een Product Owner, een Scrum Master en developers. De Scrum Guide is de officiële beschrijving van Scrum. Het werkproces [Scrum met AI](../werkprocessen/scrum-ai.md) volgt Scrum.

### Scrum Master
In Scrum met AI: de rol die de vaste momenten leidt en blokkades aanpakt. In de andere werkprocessen heet deze rol Flow lead. Lees [Flow lead / Scrum Master](../rollen/flow-lead.md).

### Securityreview
Een controle van de code op beveiligingsrisico's. Een agent doet die controle. Een open risico accepteert de Security Engineer met naam.

### Serverinstelling
Een instelling op de git-server die de wizard voorstelt, bijvoorbeeld branchbeveiliging. Bij elke serverinstelling toont de wizard hoe je die terugdraait. Niet gebruiken: opdracht voor de server.

### Sessie
Eén gesprek met de agent in Claude Code, van de start tot het einde. Een nieuwe sessie start met het [bordoverzicht](#bordoverzicht).

### Sessie met toezicht
Een sessie waarin een persoon zelf met de agent werkt en elke stap volgt. Het tegendeel is werk zonder toezicht: de agent werkt dan alleen. In het autonome proces gelden in een sessie met toezicht dezelfde regels: pull request, checks en de Go. Niet gebruiken: overdracht naar een ander proces, Handed over.

### Signaal
Een ja-of-neeregel op het item die zegt welk beslismoment later komt. "UI work: yes" betekent: het item heeft schermwerk, dus de UX Designer keurt later het ontwerp goed. "Architecture signal: yes" betekent: het item raakt de opbouw van het systeem. De Tech Lead keurt dan een technisch ontwerp goed.

### Skill
Een vaste werkinstructie voor de agent, bijvoorbeeld voor het schrijven van een story. Een skill hoort bij een [plugin](#plugin).

### Spike
Een kort onderzoek met een vraag, een tijdslimiet en een besluit.

### Sprint
In Scrum met AI: een vaste periode van 1 week of 2 weken. Met 2 tot 3 mensen duurt een sprint 1 week, met 4 tot 9 mensen 2 weken. De sprint heeft één doel: het sprintdoel. Kanban en Scrumban hebben geen sprint.

### Sprint Backlog
In Scrum met AI: de kolom met de items die de developers voor de sprint kozen en nog niet startten.

### Sprint Planning
In Scrum met AI: het overleg op de eerste dag van de sprint. De developers kiezen dan items uit Ready, samen met de Product Owner.

### Sprint Review
In Scrum met AI: het overleg op de laatste dag van de sprint, voor de retrospective. De Product Owner zegt daar of het sprintdoel gehaald is.

### Squash
In git: alle commits van een branch samenvoegen tot één nieuwe commit op main.

### SRE
Site Reliability Engineering. De rol SRE / Operations houdt de dienst in productie betrouwbaar en leidt het antwoord op een incident. Lees [SRE / Operations](../rollen/sre.md).

### Story
Een item met een nieuw stuk gedrag voor een gebruiker. Een story krijgt acceptatiecriteria en een Behaviour spec. In het Engels: user story.

### Sub-agent
Een agent die een sessie van Claude Code start voor één deeltaak. De sub-agent weet alleen wat hij voor die taak krijgt, en geeft zijn resultaat terug aan de sessie.

### Tag
In git: een vaste naam voor één commit, bijvoorbeeld `v1.5`. De pipeline zet de tag na de Go. Niet gebruiken: label (in git).

### Tracker
Het systeem met de items: Jira, Azure DevOps, GitHub, GitLab of Linear.

### Trunk-based
Een git-werkwijze: iedereen voegt vaak samen in één branch, main, met branches van hooguit een paar dagen.

### Uitvoerende engineer
De rol in de teamprocessen: de engineer die het werk uitvoert en het onderzoek van de agent controleert. In het autonome proces keurt de [Release Manager](#release-manager) het onderzoek goed (check 1), niet de uitvoerende engineer. Lees [Een hotfix uitbrengen](../howto/hotfix.md#wie-keurt-het-onderzoek-goed).

### Upstream
In git: de oorspronkelijke repository waarvan een fork een kopie is.

### Vangrails
Regels voor agents: wat een agent nooit mag, en waarvoor hij eerst toestemming vraagt.

### Verborgen tests
Tests die een verse agent schrijft, zonder de code te zien. Ze controleren het werk van de bouwer.

### Verfijnen
Een item klaarmaken om te bouwen, in de kolom Refining. Een verse agent kijkt met de drie blikken naar het item. Open vragen gaan in één bericht naar de Product Owner. Het verfijnen duurt maximaal drie rondes.

### Verfijnstop
Het aantal items in Ready waarboven er geen nieuw verfijnwerk start. De verfijnstop is geen kolomlimiet: een goedgekeurd item komt altijd in Ready, ook boven de verfijnstop. Niet gebruiken: limiet van Ready, kolomlimiet van Ready.

### Vergrendelde test
Een test van een regel die de agent niet mag aanpassen. Niet gebruiken: slot, geblokkeerde test.

### Verplaatsstap
Het deel van de plugin dat een item na een besluit naar de volgende kolom zet (gepland).

### Verse agent
Een agent die het eerdere werk niet kent. Zo kijkt hij met een frisse blik.

### Vingerafdruk
Een code die een script uit de tekst van de Behaviour spec berekent. Een andere code betekent: de tekst is veranderd.

### Vlag
Een markering op een kaart. Het item blijft in zijn kolom. Voorbeelden: "geblokkeerd", "waiting for Product Owner" en "rolled back". Niet verwarren met een feature flag.

### Weg terug
Een developer stuurt een item terug naar Refining met `return <key> <reden>`.

### Werk in uitvoering
Items die gestart zijn en nog niet klaar. Niet gebruiken: WIP.

### Werkproces
De afspraken van het team: ritme, bord, kolommen, beslismomenten en checks. Kort: proces. Er zijn vijf werkprocessen: Kanban, Scrum met AI, Scrumban, Standaard Agile en Autonoom. Lees [Een werkproces kiezen](../05-kies-je-werkproces.md).

### Wet van Little
Een rekenregel: gemiddelde doorlooptijd = gemiddeld werk in uitvoering gedeeld door gemiddelde doorvoer. De regel klopt alleen over een afgelopen periode.

### WIP-limiet
Een ander woord voor kolomlimiet. WIP staat voor work in progress: werk in uitvoering. Deze handleiding zegt kolomlimiet: lees [Kolomlimiet](#kolomlimiet).

### Wizard
Het commando `/setup` in Claude Code. De wizard richt het project één keer in: rollen, werkproces, git-werkwijze, checks en vangrails. Met `express` neem je alle aanbevolen keuzes in één keer over. Lees [Een project inrichten](../howto/project-inrichten.md).

### Worktree
Een extra map van dezelfde git-repository, met een andere branch.

### Zachte check
Een check die meldt, maar die iemand kan omzeilen.

Bron: het ontwerp van de werkprocessen (20 december 2026). De wet van Little komt uit de procesbeschrijving van Scrumban. Die noemt als bron een artikel van Daniel Vacanti (Scrum.org, mei 2018). De git-begrippen komen uit de documentatie van git, GitHub en GitLab. Zie ook de sectie [Git](../git/overzicht.md).

## Woorden van de tracker

Elke tracker gebruikt eigen woorden voor hetzelfde ding. De volgende tabel zet ze naast de woorden van deze handleiding.

| In deze handleiding | Jira | Azure DevOps | GitHub | GitLab | Linear |
|---|---|---|---|---|---|
| Item | Issue | Work item | Issue | Issue of work item | Issue |
| Kolom | Status | State en kolom | Veld Status in een project | Status of label | Status |
| Label | Label | Tag | Label | Label | Label |
