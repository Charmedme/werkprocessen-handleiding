---
type: naslag
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Rollen en hun taken
---

# Rollen en hun taken

![Vier mensen rond een tafel, elk met een eigen rol. Een AI-agent geeft een kaart door.](illustraties/02TeamAndAgent.png)

> **In het kort**
>
> * Een rol is een set taken, geen functietitel. Eén persoon kan meer rollen combineren.
> * Welke rollen je nodig hebt, hangt af van je [werkproces](naslag/begrippen.md#werkproces). Elke pagina van een werkproces heeft een tabel met de rollen.
> * In elk werkproces zijn drie rollen verplicht: de [Product Owner](naslag/begrippen.md#product-owner) (of de [aanvrager](naslag/begrippen.md#aanvrager)), de [Release Manager](naslag/begrippen.md#release-manager) en de [AI-agent](naslag/begrippen.md#ai-agent).

Op deze pagina zoek je op wat een rol doet en wat die rol beslist. Het is naslag. Begin daarom bij de pagina van je werkproces: daar staat welke rollen verplicht zijn en welke optioneel. Kom hier terug als je meer over een rol wilt weten.

## Alle rollen op een rij

Eerst zie je elke rol met zijn doel en zijn besluiten. Klik op een rol voor de eigen pagina van die rol.

| Rol | Doel in één zin | Beslist |
|---|---|---|
| [Product Owner](rollen/product-owner.md) | Beslist wat het team bouwt en in welke volgorde | Doel, open vragen, ready, stop en volgorde |
| [Business Analyst](rollen/business-analyst.md) | Maakt van een behoefte regels en voorbeelden | Niets (bereidt voor) |
| [UX Designer](rollen/ux-designer.md) | Ontwerpt de stappen, schermen en toestanden | Het UX-ontwerp |
| [Developer](rollen/developer.md) | Bouwt de wijziging met de tests | Plan, openen van de [pull request](naslag/begrippen.md#pull-request), review van een ander |
| [Tech Lead / Architect](rollen/tech-lead.md) | Houdt het ontwerp van het systeem gezond | Het technische ontwerp |
| [Test Engineer](rollen/test-engineer.md) | Test het product en zoekt fouten | Het risico dat een persoon test |
| [QA Engineer](rollen/qa-engineer.md) | Verbetert het proces zodat fouten wegblijven | Een wijziging van een [kwaliteitspoort](naslag/begrippen.md#kwaliteitspoort) |
| [Security Engineer](rollen/security-engineer.md) | Verkleint het beveiligingsrisico | Acceptatie van een risico |
| [DevOps Engineer](rollen/devops-engineer.md) | Bouwt de weg van [commit](naslag/begrippen.md#commit) naar productie | Beheertaken op de git-server |
| [Release Manager](rollen/release-manager.md) | Beslist wanneer werk live gaat | Go, [no-go](naslag/begrippen.md#no-go) en [rollback](naslag/begrippen.md#rollback) |
| [SRE / Operations](rollen/sre.md) | Houdt de dienst betrouwbaar en leidt een [incident](naslag/begrippen.md#incident) | [Expedite](naslag/begrippen.md#expedite) en rollback |
| [Flow lead / Scrum Master](rollen/flow-lead.md) | Houdt het proces werkend en beter | Regels en limieten, met het team |
| [Technical Writer](rollen/technical-writer.md) | Maakt juiste documentatie die je snel vindt | Gepubliceerde gebruikerstekst |
| [AI-agent](rollen/ai-agent.md) | Bereidt voor, voert uit en controleert | Niets |

Ready is het besluit dat een [item](naslag/begrippen.md#item) klaar is om te bouwen. De Go is het besluit dat werk naar productie mag. Go is hier geen programmeertaal.

SRE staat voor Site Reliability Engineering. De [Reviewer](naslag/begrippen.md#reviewer) is een andere [developer](naslag/begrippen.md#developer) en heeft geen eigen pagina. De Product Manager heeft ook geen eigen pagina. In deze [plugins](naslag/begrippen.md#plugin) neemt de Product Owner die rol erbij, alleen bij een [epic](naslag/begrippen.md#epic) of een [spike](naslag/begrippen.md#spike).

## Zes rollen in beeld

Zes van deze rollen zie je ook als kaart.

![Zes rolkaarten: Product Owner, Developer, Test Engineer, QA Engineer, Release Manager en AI-agent.](img/rollen.svg "Zes rollen in beeld, elk met drie taken.")

De kaarten tonen zes rollen met hun doel en drie taken. Elke rol heeft een eigen kleur en een eigen pictogram. De naam van de rol staat er altijd bij, want de kleur alleen zegt niets.

## Welke rollen elk werkproces nodig heeft

Nu je de rollen kent, zie je per werkproces welke rol verplicht is en welke optioneel.

| Rol | Kanban | Scrum met AI | Scrumban | Standaard Agile | Autonoom |
|---|---|---|---|---|---|
| [Product Owner](rollen/product-owner.md) | Verplicht | Verplicht | Verplicht | Verplicht | Verplicht (als aanvrager) |
| [Business Analyst](rollen/business-analyst.md) | Optioneel | Optioneel | Optioneel | Optioneel | Optioneel |
| [UX Designer](rollen/ux-designer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [Developer](rollen/developer.md) | Verplicht | Verplicht | Verplicht | Verplicht | Niet van toepassing |
| Reviewer (een andere developer) | Verplicht | Verplicht | Verplicht | Verplicht | Niet van toepassing |
| [Tech Lead / Architect](rollen/tech-lead.md) | Optioneel | Optioneel | Optioneel | Optioneel | Verplicht (als [proceseigenaar](naslag/begrippen.md#proceseigenaar)) |
| [Test Engineer](rollen/test-engineer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [QA Engineer](rollen/qa-engineer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [Security Engineer](rollen/security-engineer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [DevOps Engineer](rollen/devops-engineer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Verplicht |
| [Release Manager](rollen/release-manager.md) | Verplicht | Verplicht | Verplicht | Verplicht | Verplicht |
| [SRE / Operations](rollen/sre.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [Flow lead / Scrum Master](rollen/flow-lead.md) | Verplicht | Verplicht | Verplicht | Niet van toepassing | Niet van toepassing |
| [Technical Writer](rollen/technical-writer.md) | Optioneel | Optioneel | Optioneel | Optioneel | Niet van toepassing |
| [AI-agent](rollen/ai-agent.md) | Verplicht | Verplicht | Verplicht | Verplicht | Verplicht |

De tabel volgt het ontwerp van de plugin. De methode zelf kan anders zijn: [Kanban](naslag/begrippen.md#kanban) eist geen enkele rol. De rollen in de Kanban-kolom zijn dus verplicht in deze opzet, niet in Kanban zelf. Werk je alleen, dan combineer je alle verplichte rollen. Wat er dan verandert, staat op elke pagina van een werkproces.

## Wie beslist op welk moment

Elke rol heeft eigen besluiten. De tabel toont bij elk moment de rol die beslist.

| Moment | Rol |
|---|---|
| Doel en [route](naslag/begrippen.md#route), open vragen, ready, stop en bevindingen na de release | Product Owner |
| Planning of [aanvullen](naslag/begrippen.md#aanvullen): welke klare items het team oppakt | Product Owner en developers, met de [Flow lead](naslag/begrippen.md#flow-lead) |
| Plan, vergrendelde test bij hoog risico (een test die de agent niet mag aanpassen) en openen van de pull request | Developer |
| UX-ontwerp | UX Designer |
| Technisch ontwerp | Tech Lead / Architect |
| Review van de pull request | Reviewer: een andere developer, nooit de maker |
| Go voor productie | Release Manager |
| Onderzoek van een hotfix goedkeuren (check 1, alleen in Autonoom) | Release Manager. Dat kan elke persoon zijn, bijvoorbeeld een engineer |
| Incident | [Incident-eigenaar](naslag/begrippen.md#incident-eigenaar): per werkproces de rol SRE / Operations of de Release Manager |
| Review en [retrospective](naslag/begrippen.md#retrospective) | Product Owner voor het resultaat, Flow lead met het team voor het proces |

## Test Engineer of QA Engineer?

Deze twee rollen lijken op elkaar, maar ze kijken naar iets anders. De tabel zet ze naast elkaar.

| Onderwerp | Test Engineer | QA Engineer |
|---|---|---|
| Kijkt naar | Het product: dit item, deze build | Het proces: hoe het team elk item maakt en controleert |
| Vraag | "Doet het wat de regel zegt, en wat doet het nog meer?" | "Waarom kwam deze fout zo ver, en welke check stopt de volgende?" |
| Levert | Testgevallen, [verborgen tests](naslag/begrippen.md#verborgen-tests), testnotities en [bug-items](naslag/begrippen.md#bug) | Checks, kwaliteitspoorten in [CI](naslag/begrippen.md#ci), het kwaliteitsverslag en acties voor de retrospective |

Er is geen aparte testkolom op het [bord](naslag/begrippen.md#bord). Testen gebeurt tijdens het bouwen en in de review. De Test Engineer verplaatst zelf geen item.

## Rollen combineren in een klein team

In een klein team heeft één persoon vaak meer rollen. Deze tabel gaat over de grootte van het team, niet over het werkproces. Het is een voorstel voor de [wizard](naslag/begrippen.md#wizard), geen feit over teams.

| Team | Wie | Rollen |
|---|---|---|
| Alleen | Jij | Alle rollen. Agents geven de tweede blik, in plaats van een tweede persoon. Bij jouw Go kijkt er weer een mens naar het werk. |
| 2 tot 3 mensen | Persoon A | Product Owner, Business Analyst, Product Manager, vaak ook Release Manager |
| | Persoon B | Developer, Tech Lead en DevOps Engineer. Reviewer van persoon C. |
| | Persoon C | Developer, Test Engineer en incident-eigenaar. Reviewer van persoon B. |
| | Het team, om de beurt | Flow lead, en QA Engineer in de retrospective |
| | Een agent, met een persoon die beslist | UX Designer, Security Engineer en Technical Writer |
| 4 tot 9 mensen | Aparte mensen | Product Owner, UX Designer, Tech Lead, de developers, en een Test Engineer als het risico erom vraagt |
| | Gecombineerde rollen | Business Analyst met Product Owner. Flow lead met developer. Release Manager met Tech Lead of Product Owner. |

<details>
<summary>Vijf grenzen aan het combineren van rollen</summary>

1. De reviewer van een pull request is nooit de maker ervan.
2. De persoon die een item goedkeurt, is geen agent. Bij een Product Owner met een Business Analyst is het niet de Business Analyst die het item schreef.
3. Het project noemt de persoon die de Go geeft bij naam. Dat mag de Product Owner zijn.
4. Het ontwerp noemt de persoon die een open beveiligingsrisico accepteert.
5. Een productbesluit heeft één eigenaar: de Product Owner. Een technisch besluit heeft één eigenaar: de developer of de Tech Lead.

</details>
