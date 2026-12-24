---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: De git-werkwijzen
---

# De git-werkwijzen

> **In het kort**
>
> * Een git-werkwijze bepaalt welke branches er zijn, hoe lang ze leven en hoe een release ontstaat.
> * Deze pagina toont vier werkwijzen: trunk-based, GitHub flow, releasebranches en git flow.
> * De [wizard](../naslag/begrippen.md#wizard), het commando `/setup`, raadt per [werkproces](../naslag/begrippen.md#werkproces) één werkwijze aan. In elk proces komt een [item](../naslag/begrippen.md#item) met een squash op [main](../naslag/begrippen.md#main): alle commits van de branch worden één commit.

Een git-werkwijze is een afspraak over branches. Met die afspraak weet je team hoe code van een branch naar productie gaat. Op deze pagina zie je welke werkwijze bij jouw werkproces past, en waarom. Zo begrijp je wat de wizard je aanraadt.

Een werkwijze beantwoordt drie vragen. Welke branches blijven altijd bestaan? Waar start een nieuwe branch? Hoe komt een fix in productie?

Een paar woorden die je op deze pagina tegenkomt. Een tag is een vaste naam voor één commit, zoals v1.5. Een releasebranch is een branch voor één versie in productie. Een cherry-pick kopieert een commit naar een andere branch. Een merge commit is een commit met twee ouders.

Een release is een tag op main na de Go. De Go is het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat een wijziging naar productie mag. Go is hier geen programmeertaal.

Je begint met het advies per werkproces. Daarna lees je hoe elke werkwijze werkt. Je ziet een diagram en de weg van een [feature](../naslag/begrippen.md#feature), een [bug](../naslag/begrippen.md#bug) en een [hotfix](../naslag/begrippen.md#hotfix).

## Welke werkwijze past bij je werkproces?

| Werkproces | Git-werkwijze | Samenvoegen | Release |
|---|---|---|---|
| [Kanban](../naslag/begrippen.md#kanban) | Trunk-based: één item, één korte branch, één [pull request](../naslag/begrippen.md#pull-request) | Squash | Een tag op main na de Go |
| Scrumban | Trunk-based: één item, één korte branch, één pull request | Squash | Een tag op main na de Go |
| Standaard Agile | Trunk-based, met een releasebranch alleen als één release extra werk nodig heeft | Squash | Een tag op main na de Go, minstens één keer per [iteratie](../naslag/begrippen.md#iteratie) |
| Scrum met AI | Trunk-based, met releasebranches als het team één keer per [sprint](../naslag/begrippen.md#sprint) uitrolt | Squash | Een tag op main na de Go |
| Autonoom | GitHub flow: niets op main voor de Go | Squash | Een tag op de uitgerolde commit na de Go |

Eén repository volgt één werkproces. Lees [Twee afspraken voor elke repository](overzicht.md#twee-afspraken-voor-elke-repository).

Nu volgen de vier werkwijzen, één voor één. In de diagrammen staat een streep in plaats van een schuine streep, bijvoorbeeld feat-K12. Codes zoals K12, K20, A3, H2 en S5 zijn voorbeelden van de key van een item. M130 staat voor sprint 130.

## Trunk-based: korte branches van main

Trunk-based betekent: iedereen werkt op één hoofdbranch, main. Een branch leeft kort, hooguit een paar dagen.

![Trunk-based. Drie rijen: main, feat-K12 en fix-K20. Twee korte branches gaan met squash terug naar main. Tags v1.4 en v1.5 staan op main.](../img/git-trunk-based.svg "Trunk-based: korte branches van main, elk item met een squash terug, een tag na de Go.")

Het diagram toont drie rijen: main, feat-K12 en fix-K20. Beide branches starten bij de commit met tag v1.4. Eerst komt K20 met een squash op main, daarna K12. Na de Go staat tag v1.5 op main.

| Soort werk | Weg |
|---|---|
| Feature | Een branch van main, een pull request met review, een squash naar main, daarna een tag na de Go |
| Bug | Dezelfde weg als een feature, met eerst een test die faalt |
| Hotfix | Een fix op main met een test en een eigen pull request. Staat er op main ook werk dat nog geen Go kreeg? Dan gaat daarna een kopie naar een releasebranch. |

- **Past bij:** teams die vaak uitrollen. DORA, een onderzoeksprogramma naar softwareteams, raadt aan: hooguit drie actieve branches, en minstens één keer per dag naar main.
- **Past niet bij:** het autonome proces. Daar wacht een pull request op de Go, soms dagen. Dat is langer dan één dag.

## GitHub flow: één branch per wijziging

GitHub flow heeft één vaste branch: main. Elke wijziging krijgt een eigen branch en een pull request.

![GitHub flow. Drie rijen: main, feat-A3 en fix-A4. Elke branch gaat na review met squash naar main. Op main staan de tags v7, v8 en v9.](../img/git-github-flow.svg "GitHub flow: een branch per wijziging, samenvoegen na de review, daarna gaat de branch weg.")

Het diagram toont drie rijen: main, feat-A3 en fix-A4. Feat-A3 heeft twee commits en gaat na de review met een squash naar main: tag v8. Daarna gaat fix-A4 dezelfde weg: tag v9.

| Soort werk | Weg |
|---|---|
| Feature | Een branch van main, commits, een pull request, een review, de merge na goedkeuring, daarna gaat de branch weg |
| Bug | Dezelfde weg als een feature |
| Hotfix | GitHub flow beschrijft geen hotfix. Het autonome proces gebruikt een eigen branch en pull request. Na de checks en de Go volgen de merge en de uitrol. |

- **Past bij:** continue levering met één vaste branch. Continue levering betekent: elke wijziging gaat in kleine stappen direct naar productie. Driessen, de bedenker van git flow, raadt GitHub flow dan aan.
- **Past niet bij:** software met meer versies tegelijk in gebruik. Kijk dan naar releasebranches of git flow.

In het autonome proces komt niets op main voor de Go. Zo bevat main alleen versies met een Go. Een [rollback](../naslag/begrippen.md#rollback) zet productie terug op de vorige versie. Zo komt er nooit werk zonder Go live.

## Releasebranches (Release Flow): een branch per release

Bij Release Flow gaat al het werk naar main. Voor elke release snijdt het team een releasebranch van main. Die branch gaat nooit terug naar main.

![Release Flow. Drie rijen: main, topic-H2 en release/M130. De fix H2 gaat met squash naar main. Een stippellijn brengt een kopie naar release/M130.](../img/git-release-flow.svg "Release Flow: de fix gaat eerst naar main, daarna gaat een kopie naar de releasebranch.")

Het diagram toont drie rijen: main, topic-H2 en release/M130. Aan het einde van sprint 130 start de releasebranch. De fix H2 gaat met pull request 1 en een squash naar main. Daarna brengt een cherry-pick met pull request 2 een kopie naar release/M130.

In dit ontwerp begint de naam van elke releasebranch met `release/`. Zo beschermt één regel op de server ze allemaal. Microsoft noemt zijn branches zelf `releases/M130`, met een s. Bron: de blog van Edward Thomson over Release Flow (2018).

| Soort werk | Weg |
|---|---|
| Feature | Een korte branch van main, een pull request naar main, een squash, daarna gaat de branch weg |
| Bug | Dezelfde weg als een feature |
| Hotfix | Eerst een pull request met de fix naar main. Daarna een cherry-pick naar de releasebranch, met een tweede pull request. |

- **Past bij:** grote teams met een vast ritme van releases. Het team van Azure DevOps bij Microsoft voegde er in 2018 meer dan 200 pull requests per dag mee samen. Dat team heette toen nog VSTS (Visual Studio Team Services).
- **Past niet bij:** het autonome proces. Daar staat niets op main voor de Go.
- Elke actieve releasebranch is een extra versie om te onderhouden.

## Git flow: twee vaste branches

Git flow heeft twee vaste branches: main en develop. Features, releases en hotfixes krijgen elk een eigen soort branch.

![Git flow. Vier rijen: main, develop, feature-S5 en release-1.1. Elke samenvoeging is een merge commit. Tags 1.0 en 1.1 staan op main.](../img/git-git-flow.svg "Git flow: feature naar develop, release naar main en terug naar develop, elke keer met een merge commit.")

Het diagram toont vier rijen: main, develop, feature-S5 en release-1.1. Feature-S5 gaat met een merge commit naar develop. Daarna start release-1.1 van develop. De release gaat met een merge commit naar main, met tag 1.1. Daarna gaat de release met een merge commit terug naar develop.

| Soort werk | Weg |
|---|---|
| Feature | Een branch van develop, daarna een merge commit naar develop |
| Bug | Git flow beschrijft geen aparte bug. Een bug volgt de weg van een feature. |
| Hotfix | Een hotfix-branch van main en een merge commit naar main met een tag. Daarna gaat de fix terug naar develop of naar de open releasebranch. |

- Op een releasebranch komt alleen werk om de release stabiel te maken, geen nieuwe features.
- **Past bij:** software met versies die naast elkaar in gebruik zijn.
- **Past niet bij:** continue levering. De bedenker raadt dan een eenvoudiger werkwijze aan, zoals GitHub flow.

## Hoe je branches en tags noemt

Welke werkwijze je ook kiest, de namen volgen één patroon. Zo herken je elke branch op de server.

| Soort | Naam | Voorbeeld |
|---|---|---|
| Branch van een item | `<type>/<key>-<slug>`, type `feat`, `fix`, `chore`, `spike` of `hotfix` | `fix/SHOP-20-btw-korting` |
| Branch met de kopie van een hotfix | `hotfix/<key>-pick` | `hotfix/SHOP-31-pick` |
| Releasebranch | `release/<tag in productie>` | `release/v1.4` |
| Tag | Het patroon dat de wizard vond, anders `v<major>.<minor>.<patch>` | `v1.4.1` |

De `<key>` is de vaste code van het item, zoals `SHOP-20`. De `<slug>` is een paar woorden over het item. Het type zegt wat voor item het is. Zo is `feat` een feature en `fix` een bug. Verder is `chore` een [klus](../naslag/begrippen.md#klus), `spike` een [spike](../naslag/begrippen.md#spike) (een kort onderzoek) en `hotfix` een hotfix.

Een releasebranch kan dezelfde serverregels krijgen als main. Lees [Twee afspraken voor elke repository](overzicht.md#twee-afspraken-voor-elke-repository).

Bronnen:

- [Microsoft Learn, Git branching guidance](https://learn.microsoft.com/en-us/azure/devops/repos/git/git-branching-guidance)
- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [Trunk Based Development, Short-lived feature branches](https://trunkbaseddevelopment.com/short-lived-feature-branches/): een branch leeft hooguit een paar dagen
- [Trunk Based Development, Branch for release](https://trunkbaseddevelopment.com/branch-for-release/): de fix eerst op main, met een test, dan een cherry-pick
- [GitHub Docs, GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Driessen, A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/)
- [Atlassian, Gitflow workflow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow)
- [DORA, Trunk-based development](https://dora.dev/capabilities/trunk-based-development/)
- [Thomson, Release Flow](https://devblogs.microsoft.com/devops/release-flow-how-we-do-branching-on-the-vsts-team/)
- Ontwerp van de werkprocessen: de git-regels per werkproces. Ook het onderzoek naar git-werkwijzen. De besluiten van de eigenaar van de werkprocessen over de integratiemethode en hotfixes. Ook die over één werkproces per repository en de serverregels voor releasebranches.

## Lees verder

- [Bug en hotfix per werkproces](bug-en-hotfix.md)
- [Een integratiemethode kiezen](integratiemethode.md)
