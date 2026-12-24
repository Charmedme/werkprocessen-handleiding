---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Git in de werkprocessen
---

# Git in de werkprocessen

> **In het kort**
>
> * Elk [item](../naslag/begrippen.md#item) krijgt één eigen branch en één pull request. De [agent](../naslag/begrippen.md#ai-agent) voegt nooit samen.
> * Een item komt meestal met een squash op [main](../naslag/begrippen.md#main): alle [commits](../naslag/begrippen.md#commit) van de branch worden één commit. Soms past een andere methode.
> * Deze sectie toont per [werkproces](../naslag/begrippen.md#werkproces) waar de git-stappen op het [bord](../naslag/begrippen.md#bord) staan.

Op het bord zie je waar een item staat. In git zie je wat er met de code gebeurt. Deze pagina laat zien hoe die twee samenhangen. Zo weet je bij elke [kaart](../naslag/begrippen.md#kaart) welke git-stap net gebeurde, en wie de volgende zet.

Eerst vier woorden die je overal in deze sectie tegenkomt. Git houdt de geschiedenis van de code bij. Een branch is een eigen tak voor één item. Een pull request is het voorstel om die branch samen te voegen met main. Een tag is een vaste naam voor één commit, bijvoorbeeld `v1.5`.

Deze pagina geeft het overzicht. De andere pagina's van deze sectie gaan dieper.

## Waar staat je item na elke git-stap?

De git-stappen zitten vast aan de [kolommen](../naslag/begrippen.md#kolom) van je bord. De tabel toont in welke kolom het item staat na elke git-stap. Elk werkproces geeft de kolommen een eigen naam. Wat de vijf werkprocessen zijn, lees je in [Een werkproces kiezen](../05-kies-je-werkproces.md).

In de tabel staat ook de Go. De Go is het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat een wijziging naar productie mag. Go is hier dus geen programmeertaal. Lees [Go](../naslag/begrippen.md#go).

| Git-stap | Kanban | Scrum met AI | Scrumban | Standaard Agile | Autonoom |
|---|---|---|---|---|---|
| De agent maakt de branch | **In progress** | **In Progress** | **Design** | **In progress** | **Building** |
| De agent opent de pull request | **In review** | **In Review** | **Review** | **In review** | **Verifying** |
| Het item komt op main | **Ready to release** | **Done** | **Release** | **Merged** | **Releasing** of **Done**, na de Go |
| De [pipeline](../naslag/begrippen.md#pipeline) zet de tag | **Done** | **Released** | **Done** | **Done** | **Done** |

In de vier teamprocessen voegt een persoon samen. Daarna wacht het item op de Go. In het [autonome proces](../werkprocessen/autonoom.md) komt niets op main voor de Go. Daar voegt de git-server samen, nadat de Release Manager de Go gaf.

Welke kolom je ook gebruikt, een paar regels gelden altijd. Die lees je hierna.

## De regels die altijd gelden

- Elk item krijgt één eigen branch met de naam `<type>/<key>-<slug>`, bijvoorbeeld `fix/SHOP-20-btw-korting`. De [key](../naslag/begrippen.md#key) is de vaste code van het item, zoals `SHOP-20`. De slug is een paar woorden over het item, zoals `btw-korting`. De agent maakt de branch bij de eerste bouwstap.
- De agent pusht alleen zijn eigen branch, pas na jouw [beslissingswoord](../naslag/begrippen.md#beslissingswoord) `pr <key>`. Hij pusht nooit naar main, naar een [releasebranch](../naslag/begrippen.md#releasebranch) of een tag.
- De agent doet nooit een force push. Een force push vervangt de branch op de server. Daarbij kunnen commits verloren gaan.
- Een persoon voegt samen, na de goedkeuring van een ander en groene checks. In het autonome proces doet de server dat na de Go.
- De pipeline zet de tag na de Go. De vorige tag is het punt om naar terug te draaien.
- Een [revert](../naslag/begrippen.md#revert) is een nieuwe pull request met een eigen review.
- Het [bordoverzicht](../naslag/begrippen.md#bordoverzicht) meldt elke branch die ouder is dan één werkdag. Dat is een waarschuwing, geen stop.

## Twee afspraken voor elke repository

Twee afspraken komen op meer pagina's van deze handleiding terug. Hier lees je ze helemaal.

**Eén repository volgt één werkproces.** De [wizard](../naslag/begrippen.md#wizard) (het commando `/setup`) legt dat per repository vast. Wil een team een ander werkproces voor dezelfde code? Dan krijgt dat team een eigen repository.

**Een releasebranch kan dezelfde regels krijgen als main.** De wizard biedt voor elke releasebranch (`release/*`) dezelfde serverregels aan als voor main.

Zet je die regels aan, dan eist de git-server ook op een releasebranch een review. Dat lukt alleen als je abonnement van de git-server zulke regels ondersteunt. Lukt het niet, dan blijft de check een [zachte check](../naslag/begrippen.md#zachte-check): de check meldt, maar iemand kan hem omzeilen. De wizard meldt dat. Lees [Wat je abonnement moet kunnen](../howto/harde-checks-aanzetten.md#wat-je-abonnement-moet-kunnen).

## De besluiten over git

De regels en afspraken hierboven komen uit besluiten van de eigenaar van de werkprocessen. De tabel zet ze op een rij, met de pagina die elk besluit uitlegt. Ze gelden in elk werkproces.

Een paar woorden in de tabel:

- Een merge commit is een commit met twee ouders: main en de branch.
- Een cherry-pick kopieert één commit naar een andere branch.
- Een revert maakt een eerdere commit ongedaan met een nieuwe commit.
- Rebase zet de commits van een branch opnieuw neer, als nieuwe commits.
- Een worktree is een extra map van dezelfde repository, met een eigen branch.
- Een releasebranch is een branch voor één versie die in productie staat.
- Een terug-merge brengt de fixes van een releasebranch terug naar main, met een merge commit.
- De optie `-x` van cherry-pick zet de id van de originele commit in de boodschap van de kopie.
- [Rebase-and-merge](../naslag/begrippen.md#rebase-and-merge) zet elke commit van de branch apart op main, zonder merge commit.
- Een ondertekende commit draagt een digitale handtekening van de maker.

| Onderwerp | Besluit | Uitleg |
|---|---|---|
| Samenvoegen | Squash voor één item. Een merge commit voor een lange of gedeelde branch en voor een terug-merge. Een cherry-pick met `-x` naar een releasebranch. Een revert als nieuwe pull request. | [Een integratiemethode kiezen](integratiemethode.md) |
| Branch bijwerken | Rebase alleen een eigen branch die nog niet gepusht is. Staat de pull request open, merge dan main in de branch. | [Een branch bijwerken](branch-bijwerken.md) |
| Hotfix | De fix gaat altijd eerst naar main. Staan er op main al wijzigingen die nog geen Go kregen? Dan kan main nog niet live. Dan gaat daarna een kopie van de fix naar een releasebranch. In het autonome proces komt de hotfix pas na de Go op main. | [Bug en hotfix per werkproces](bug-en-hotfix.md) |
| Worktrees | Elke agent en elk item dat tegelijk loopt, krijgt een eigen worktree. | [Met worktrees parallel werken](worktrees.md) |
| Eén repository | Eén repository volgt één werkproces. Een teamproces voor dezelfde code krijgt een eigen repository. | [Twee afspraken voor elke repository](#twee-afspraken-voor-elke-repository) |
| Releasebranch op de server | De wizard biedt elke releasebranch dezelfde regels aan als main. Staan ze aan en kan je abonnement het, dan eist de server ook daar een review. | [Twee afspraken voor elke repository](#twee-afspraken-voor-elke-repository) |
| Ondertekende commits | Niet verplicht. Eist een eigenaar ze toch, dan valt rebase-and-merge op GitHub af. | [Een integratiemethode kiezen](integratiemethode.md) |

## Verder lezen in deze sectie

Wil je meer weten over één onderwerp? Elke pagina hieronder gaat dieper op één deel in.

- [Een integratiemethode kiezen](integratiemethode.md): squash, merge commit, rebase, fast-forward, cherry-pick en revert.
- [Een branch bijwerken](branch-bijwerken.md): main in de branch mergen of de branch rebasen.
- [Met worktrees parallel werken](worktrees.md): meer items tegelijk, ook met meer agents.
- [De git-werkwijzen](werkwijzen.md): trunk-based, GitHub flow, releasebranches en git flow.
- [Bug en hotfix per werkproces](bug-en-hotfix.md): de kolommen en de git-stappen per proces.
- [Een wijziging terugdraaien](terugdraaien.md): rollback, revert en de revert van een revert.
- [Bijdragen vanuit een fork](forks.md): bijdragen vanuit een kopie van de repository.

Bronnen:

- [git-scm.com, git push](https://git-scm.com/docs/git-push)
- [git-scm.com, git revert](https://git-scm.com/docs/git-revert)
- [GitHub Docs, Reverting a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request)
- Ontwerp van de werkprocessen: de git-regels per werkproces. De besluiten van de eigenaar van de werkprocessen over de integratiemethode, het bijwerken van een branch en hotfixes. Ook die over worktrees en ondertekende commits. En die over één werkproces per repository en de serverregels voor releasebranches.

## Lees verder

- [Een werkproces kiezen](../05-kies-je-werkproces.md)
- [Begrippenlijst](../naslag/begrippen.md)
