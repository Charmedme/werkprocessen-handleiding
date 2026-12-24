---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Bijdragen vanuit een fork
---

# Bijdragen vanuit een fork

> **In het kort**
>
> * Wie: een bijdrager zonder schrijfrechten op de repository, en de beheerders die samenvoegen.
> * Wanneer: veel mensen dragen af en toe bij, bijvoorbeeld aan open source.
> * Niet nodig: in een team van deze werkprocessen. Daar werkt iedereen met branches in één repository.
> * Wat je nodig hebt: een account op de git-server en leesrechten op de oorspronkelijke repository.
> * Resultaat: je bijdrage staat als [pull request](../naslag/begrippen.md#pull-request) in de oorspronkelijke repository.

Werk je mee aan een project waar je geen schrijfrechten hebt? Dan werk je vanuit een fork. Op deze pagina lees je wanneer dat past en hoe je een bijdrage doet.

Een fork is een repository die start als kopie van een andere repository. Die andere repository heet [upstream](../naslag/begrippen.md#upstream). Je werkt in je fork en stelt je werk voor met een pull request naar upstream.

## Wanneer past een fork?

Een fork is niet altijd nodig. De tabel toont wanneer hij past.

| Situatie | Fork | Reden |
|---|---|---|
| Veel bijdragers die af en toe of eenmalig iets doen | Ja | Microsoft raadt dan de werkwijze met forks aan |
| Een klein team van 2 tot 5 developers | Meestal niet | Microsoft noemt een fork dan misschien niet nodig |
| Een team in één van deze werkprocessen | Nee | Elk [item](../naslag/begrippen.md#item) krijgt een eigen branch in één repository |

Past een fork bij jouw situatie? Dan volg je de stappen hieronder.

## Een bijdrage doen vanuit een fork

![Fork. Drie rijen: upstream-main, fork-main en fork-feat. Fork-main haalt upstream op. De bijdrage gaat met een pull request naar upstream-main.](../img/git-fork.svg "Een fork: de bijdrage gaat met een pull request naar upstream, en de fork haalt het nieuwe werk van upstream op.")

Het diagram toont drie rijen: upstream-main, fork-main en fork-feat. De fork start als kopie van upstream. Op fork-feat staat de bijdrage. Upstream krijgt intussen nieuw werk. Fork-main haalt dat op met een merge commit: fork bijgewerkt. De bijdrage gaat met een pull request en een squash naar upstream-main.

1. Maak op de git-server een fork van de repository.
2. Clone je fork naar je eigen computer.
3. Maak in de fork een branch voor je bijdrage, bijvoorbeeld `fix/42-typfout`.
4. Commit en push je werk naar je fork.
5. Open een pull request van de branch in je fork naar de default-branch van upstream.
6. Wacht op de review. Een beheerder van upstream voegt samen. In deze werkprocessen is dat een squash voor één item: alle commits worden één commit.

## Een fork bijwerken

Upstream gaat door terwijl jij werkt. Werk je fork daarom bij voordat je verder bouwt.

1. Optioneel: koppel upstream één keer aan je clone: `git remote add upstream <url van upstream>`.
2. Haal het nieuwe werk op: `git fetch upstream`.
3. Ga naar je default-branch: `git switch main`.
4. Merge de default-branch van upstream: `git merge upstream/main`.
5. Push de bijgewerkte branch naar je fork: `git push origin main`.

Staat je pull request al open? Werk de branch van je bijdrage dan bij met een merge, niet met een rebase. Lees [Een branch bijwerken](branch-bijwerken.md).

## Terugdraaien

- Wil je je bijdrage terugtrekken? Sluit dan je pull request naar upstream.
- Stopt de merge van upstream in je fork met een conflict? Typ `git merge --abort`.
- Ging een merge van upstream mis en is hij nog niet gepusht? Typ dan direct `git reset --hard ORIG_HEAD`. Wat ORIG_HEAD is, lees je in [Een branch bijwerken](branch-bijwerken.md#terugdraaien).

## Controleren of het werkt

- `git log --oneline main..upstream/main` toont niets meer: je fork heeft alles van upstream.
- De pull request meldt geen conflict.

Bronnen:

- [Microsoft Learn, Forks](https://learn.microsoft.com/en-us/azure/devops/repos/git/forks)
- [GitHub Docs, Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)
- [GitHub Docs, About forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)
- Ontwerp van de werkprocessen: de besluiten van de eigenaar over de integratiemethode en het bijwerken van een branch.

## Lees verder

- [Een branch bijwerken](branch-bijwerken.md)
- [De git-werkwijzen](werkwijzen.md)
