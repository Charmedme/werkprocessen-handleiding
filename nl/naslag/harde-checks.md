---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Harde checks per werkproces
---

# Harde checks per werkproces

> **In het kort**
>
> * Een harde check houdt een stap tegen. Een zachte check meldt alleen, of iemand kan eromheen.
> * Kies hieronder je werkproces. Je ziet welke checks daar standaard aan staan, en welke daarvan echt tegenhouden.
> * Een check is pas hard als de [wizard](begrippen.md#wizard) het bewijs vond dat hij werkt, bijvoorbeeld een instelling op de server.

Wil je weten welke checks in jouw werkproces een stap tegenhouden? Dat zoek je hier op. Je ziet eerst wat elke check doet, en daarna per werkproces welke checks aan staan.

Ga naar: [Wat elke check doet](#wat-elke-check-doet) · [Kanban](#kanban) · [Scrum met AI](#scrum-met-ai) · [Scrumban](#scrumban) · [Standaard Agile](#standaard-agile) · [Autonoom](#autonoom)

In de wizard zet je een groep checks op `on`, `warn` of `off`. Hier heet dat: staat aan, meldt alleen, of uit.

Bron: het ontwerp van de wizard `/setup`.

## Wat elke check doet

| Moment | Werking | Hard of zacht |
|---|---|---|
| Starten van een [sessie](begrippen.md#sessie) | Je ziet het [bordoverzicht](begrippen.md#bordoverzicht) en de open flow | Alleen tonen |
| Typen van een besluit | Een [hook](begrippen.md#hook) schrijft het woord in het [logboek van besluiten](begrippen.md#logboek-van-besluiten) | Zacht |
| Aanpassen van een [vergrendelde test](begrippen.md#vergrendelde-test) | Een hook weigert. [CI](begrippen.md#ci) vergelijkt de test met main. | Hard voor de agent. Op de server alleen hard met een [code-eigenaar](begrippen.md#code-eigenaar): die moet de wijziging goedkeuren. |
| Aanpassen van [bewaakte bestanden](begrippen.md#bewaakt-bestand) | Een vraag om toestemming | Hard voor de tools van de agent |
| Uitvoeren van een gevaarlijk commando | Een regel van de [vangrails](begrippen.md#vangrails) weigert het commando | Hard voor die vorm van het commando |
| Lezen of pushen van een geheim | Een regel weigert lezen, CI zoekt geheimen | Hard als verplichte check |
| Committen door de agent | Lint en opmaak draaien eerst | Hard in de sessie |
| Committen door een persoon | Een script dat voor elke commit draait (pre-commit), zoekt geheimen | Zacht: je kunt het overslaan |
| Beëindigen van een beurt met rode tests | Een beurt is één antwoord van de agent. Eindigt die met rode tests, dan gaat de agent door tot de tests groen zijn. | Hard, met een maximum van 8 keer doorgaan |
| Pushen naar main | De server weigert | Hard op de server |
| Openen van een pull request | CI controleert de tekst en de link naar het item | Hard als verplichte check |
| Samenvoegen | Een goedkeuring van een ander en groene checks | Hard op de server |
| Verplaatsen door de agent | De check zoekt het besluit en de [kolomlimiet](begrippen.md#kolomlimiet) | Zacht: in de webpagina van de [tracker](begrippen.md#tracker) kan iemand de kaart toch verplaatsen |
| Controle van de kolomlimiet bij het oppakken | De check telt de items in de kolom | Zacht: in de webpagina van de tracker kan iemand de kaart toch verplaatsen |
| Controle van ready bij het oppakken | De [ready-check](begrippen.md#ready-check) draait opnieuw | Zacht: in de webpagina van de tracker kan iemand de kaart toch verplaatsen. Hard in Jira. |
| Verplaatsen naar Done | Bewijs: samengevoegd, notitie en groene controle | Hard in Jira, anders zacht |
| Uitrollen naar productie | Een vraag om toestemming, en een goedkeuring van de omgeving | Hard op de server met een verplichte reviewer: een mens die elke uitrol goedkeurt |
| Controle na het uitrollen | Een [controle na de release](begrippen.md#controle-na-de-release), en terugdraaien bij rood | Hard als job in de [pipeline](begrippen.md#pipeline) |
| Posten in de tracker | De agent vraagt eerst | Zacht: alleen de [skill](begrippen.md#skill) van de agent regelt dit |
| Wijzigen van instellingen in een sessie | Een hook weigert dat de sessie de gewijzigde instellingen opnieuw laadt | Hard voor het herladen |
| Uitzetten van de hooks | De wizard waarschuwt | Geen vergrendeling mogelijk |
| Uitvoeren zonder toezicht | Zonder toezicht kan de agent niemand om toestemming vragen. Wat anders een vraag is, wordt dan een weigering. Er gelden grenzen aan tijd en budget. Lees [Sessie met toezicht](begrippen.md#sessie-met-toezicht). | Hard |
| Controle van de [procesbestanden](begrippen.md#procesbestand) | CI controleert de [procesbestanden](begrippen.md#procesbestand): `.claude/process.json` en `.claude/rules/delivery.md` | Hard als verplichte check |
| Controle van de intake | Een script controleert de [intake](begrippen.md#intake) en de [risicoklasse](begrippen.md#risicoklasse) | Hard als de workflow het eerst draait |
| Opraken van het foutbudget | Het foutbudget is hoeveel storing de dienst per periode mag hebben volgens het afgesproken serviceniveau. Een voorbeeld: hoeveel minuten de dienst per maand niet werkt. Is het op, dan mogen agents niet samenvoegen. | Hard als een verplichte check het budget leest |
| Gebruiken van de [noodstop](begrippen.md#noodstop) | Elke autonome workflow leest eerst de schakelaar | Hard: alleen een beheerder zet hem om |
| Goedkeuring van de intake | Een code-eigenaar keurt de intake-pull request goed | Hard op de server |

> **Let op**
>
> Een check op de tools van de agent geldt alleen voor de agent. Wat een persoon in de terminal of in de webpagina van de tracker doet, houdt hij niet tegen. Het harde bewijs van een mens zit op de server: de review en de goedkeuring van de omgeving.

Hieronder staat per [werkproces](begrippen.md#werkproces) welke checks aan staan. De kopjes van de lijsten betekenen dit:

| Kopje | Betekenis |
|---|---|
| Staat aan en houdt tegen (`on`, hard) | De wizard zet de check aan, en de check houdt de stap echt tegen. In de tabel hierboven staat bij die check "Hard". |
| Staat aan, maar zacht (`on`) | De wizard zet de check aan. De check houdt de agent tegen of schrijft iets op, maar een persoon kan eromheen. Bijvoorbeeld: in de webpagina van de tracker kan iemand een kaart toch verplaatsen. |
| Staat aan, toont alleen (`on`) | De check houdt niets tegen. Je ziet alleen informatie, zoals het bordoverzicht. |
| Staat aan, en de server-versie wordt aangeboden | De check staat aan in [Claude Code](begrippen.md#claude-code). De wizard biedt ook een versie op de git-server aan. |
| Meldt alleen (`warn`) | De check meldt het probleem, maar houdt de stap niet tegen. |
| Aangeboden | De wizard stelt de check voor en raadt aan om ja te zeggen. De check vraagt wel beheerrechten, een abonnement of geld. Zeg je ja, dan zet de wizard hem aan. |
| Uit (`off`) | De check staat uit. |
| Verplicht in dit proces | De check staat altijd aan in dit werkproces. |
| Altijd geweigerd voor de agent | De agent mag deze stap nooit doen. |
| Jouw keuze bij de wizard | Jij kiest in de wizard of de check aan staat. |

## Kanban

**Staat aan en houdt tegen (wizardwoord `on`, hard)**

- Aanpassen van een vergrendelde test
- Aanpassen van bewaakte bestanden
- Uitvoeren van een gevaarlijk commando
- Lezen of pushen van een geheim
- Openen van een pull request
- Uitvoeren zonder toezicht
- Controle van de procesbestanden

**Staat aan, maar zacht (wizardwoord `on`)**

- Typen van een besluit
- Verplaatsen door de agent
- Controle van de kolomlimiet bij het oppakken
- Controle van ready bij het oppakken (hard in Jira)
- Verplaatsen naar Done (hard in Jira)
- Posten in de tracker

**Staat aan, toont alleen (wizardwoord `on`)**

- Starten van een sessie

**Staat aan, en de server-versie wordt aangeboden**

- Uitrollen naar productie

**Meldt alleen (wizardwoord `warn`)**

- Committen door de agent
- Uitzetten van de hooks

**Aangeboden: vraagt beheerrechten, een abonnement of geld**

- Committen door een persoon
- Pushen naar main
- Samenvoegen
- Controle na het uitrollen
- Wijzigen van instellingen in een sessie

**Uit (wizardwoord `off`)**

- Beëindigen van een beurt met rode tests
- Opraken van het foutbudget

## Scrum met AI

**Staat aan en houdt tegen (wizardwoord `on`, hard)**

- Aanpassen van een vergrendelde test
- Aanpassen van bewaakte bestanden
- Uitvoeren van een gevaarlijk commando
- Lezen of pushen van een geheim
- Openen van een pull request
- Uitvoeren zonder toezicht
- Controle van de procesbestanden

**Staat aan, maar zacht (wizardwoord `on`)**

- Typen van een besluit
- Verplaatsen door de agent
- Controle van de kolomlimiet bij het oppakken
- Controle van ready bij het oppakken (hard in Jira)
- Verplaatsen naar Done (hard in Jira)
- Posten in de tracker

**Staat aan, toont alleen (wizardwoord `on`)**

- Starten van een sessie

**Staat aan, en de server-versie wordt aangeboden**

- Uitrollen naar productie

**Meldt alleen (wizardwoord `warn`)**

- Committen door de agent
- Uitzetten van de hooks

**Aangeboden: vraagt beheerrechten, een abonnement of geld**

- Committen door een persoon
- Pushen naar main
- Samenvoegen
- Controle na het uitrollen
- Wijzigen van instellingen in een sessie

**Uit (wizardwoord `off`)**

- Beëindigen van een beurt met rode tests
- Opraken van het foutbudget

## Scrumban

**Staat aan en houdt tegen (wizardwoord `on`, hard)**

- Aanpassen van een vergrendelde test
- Aanpassen van bewaakte bestanden
- Uitvoeren van een gevaarlijk commando
- Lezen of pushen van een geheim
- Openen van een pull request
- Uitvoeren zonder toezicht
- Controle van de procesbestanden

**Staat aan, maar zacht (wizardwoord `on`)**

- Typen van een besluit
- Verplaatsen door de agent
- Controle van de kolomlimiet bij het oppakken
- Controle van ready bij het oppakken (hard in Jira)
- Verplaatsen naar Done (hard in Jira)
- Posten in de tracker

**Staat aan, toont alleen (wizardwoord `on`)**

- Starten van een sessie

**Staat aan, en de server-versie wordt aangeboden**

- Uitrollen naar productie

**Meldt alleen (wizardwoord `warn`)**

- Committen door de agent
- Uitzetten van de hooks

**Aangeboden: vraagt beheerrechten, een abonnement of geld**

- Committen door een persoon
- Pushen naar main
- Samenvoegen
- Controle na het uitrollen
- Wijzigen van instellingen in een sessie

**Uit (wizardwoord `off`)**

- Beëindigen van een beurt met rode tests
- Opraken van het foutbudget

## Standaard Agile

**Staat aan en houdt tegen (wizardwoord `on`, hard)**

- Aanpassen van een vergrendelde test
- Aanpassen van bewaakte bestanden
- Uitvoeren van een gevaarlijk commando
- Lezen of pushen van een geheim
- Openen van een pull request
- Uitvoeren zonder toezicht
- Controle van de procesbestanden

**Staat aan, maar zacht (wizardwoord `on`)**

- Typen van een besluit
- Controle van de kolomlimiet bij het oppakken
- Controle van ready bij het oppakken (hard in Jira)
- Verplaatsen naar Done (hard in Jira)
- Posten in de tracker

**Staat aan, toont alleen (wizardwoord `on`)**

- Starten van een sessie

**Staat aan, en de server-versie wordt aangeboden**

- Uitrollen naar productie

**Meldt alleen (wizardwoord `warn`)**

- Committen door de agent
- Uitzetten van de hooks

**Aangeboden: vraagt beheerrechten, een abonnement of geld**

- Committen door een persoon
- Pushen naar main
- Samenvoegen
- Verplaatsen door de agent
- Controle na het uitrollen
- Wijzigen van instellingen in een sessie

**Uit (wizardwoord `off`)**

- Beëindigen van een beurt met rode tests
- Opraken van het foutbudget

## Autonoom

**Staat aan en houdt tegen (wizardwoord `on`, hard)**

- Aanpassen van een vergrendelde test
- Uitvoeren van een gevaarlijk commando
- Lezen of pushen van een geheim
- Committen door de agent
- Beëindigen van een beurt met rode tests
- Pushen naar main
- Openen van een pull request
- Samenvoegen
- Controle na het uitrollen
- Wijzigen van instellingen in een sessie
- Controle van de procesbestanden
- Controle van de intake
- Gebruiken van de noodstop

**Staat aan, maar zacht (wizardwoord `on`)**

- Typen van een besluit
- Verplaatsen door de agent
- Controle van de kolomlimiet bij het oppakken
- Controle van ready bij het oppakken (hard in Jira)
- Verplaatsen naar Done (hard in Jira)

**Staat aan, toont alleen (wizardwoord `on`)**

- Starten van een sessie

**Verplicht in dit proces**

- Uitrollen naar productie
- Uitvoeren zonder toezicht
- Goedkeuring van de intake

**Altijd geweigerd voor de agent**

- Aanpassen van bewaakte bestanden

**Meldt alleen (wizardwoord `warn`)**

- Uitzetten van de hooks

**Aangeboden: vraagt beheerrechten, een abonnement of geld**

- Committen door een persoon
- Opraken van het foutbudget

**Jouw keuze bij de wizard**

- Posten in de tracker

Lees hoe je de checks kiest in [Harde checks aanzetten](../howto/harde-checks-aanzetten.md).
