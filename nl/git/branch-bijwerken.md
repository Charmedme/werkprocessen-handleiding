---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een branch bijwerken
---

# Een branch bijwerken

> **In het kort**
>
> * Wie: de [developer](../naslag/begrippen.md#developer) van het [item](../naslag/begrippen.md#item), of de [agent](../naslag/begrippen.md#ai-agent).
> * Wanneer: [main](../naslag/begrippen.md#main) heeft nieuwe [commits](../naslag/begrippen.md#commit) en je branch moet die ook hebben.
> * Regel: rebase alleen een eigen branch die nog niet gepusht is. Is de branch gepusht of staat de [pull request](../naslag/begrippen.md#pull-request) open, merge dan main in de branch.
> * De agent doet nooit een force push: een push die de branch op de server vervangt.
> * Wat je nodig hebt: je branch in een terminal, met al je wijzigingen in een commit.

Terwijl jij aan een item werkt, komt ander werk op main. Je branch loopt dan achter. Op deze pagina lees je hoe je hem bijwerkt zonder werk van anderen kwijt te raken.

Er zijn twee manieren: main in de branch mergen, of de branch rebasen op main. De tabel helpt je kiezen. Daarna volgen de stappen voor elke manier. In de diagrammen is feat-K12 de branch van een voorbeelditem met de key K12.

## Merge of rebase: welke kies je?

| Manier | Wat er gebeurt | Gebruik als | Push daarna |
|---|---|---|---|
| Main in de branch mergen | De branch krijgt een [merge commit](../naslag/begrippen.md#merge-commit): een commit met twee ouders. Git herschrijft niets. | De branch is gepusht, de pull request staat open of anderen werken erop | Een gewone push |
| De branch rebasen op main | Elke commit van de branch wordt een nieuwe commit na de laatste commit van main | De branch is van jou alleen en nog niet gepusht | Een gewone push, want de branch staat nog niet op de server |

Rebase betekent: je zet je commits opnieuw neer op een nieuwe basis. Dat geeft nieuwe commits met nieuwe ids. Herschrijf nooit commits waar anderen op bouwen. Wie daarop verder werkte, moet zijn geschiedenis dan met de hand herstellen.

## Zo merge je main in de branch

![Main in de branch mergen. Twee rijen: main en feat-K12. De nieuwe commit van main komt in een merge commit op feat-K12.](../img/git-bijwerken-merge.svg "Main in de branch mergen: de branch krijgt een merge commit en niets wordt herschreven.")

Het diagram toont main en feat-K12 als rijen. Op main komt een nieuwe commit. Een doorgetrokken lijn gaat van die commit naar een dubbele ring op feat-K12: de merge commit "main erin". Daarna gaat het werk op feat-K12 verder met stap 2.

1. Haal de laatste stand van de server op: `git fetch origin`.
2. Merge main in je branch: `git merge origin/main`.
3. Optioneel: los conflicten op, en commit het resultaat.
4. Draai de tests.
5. Push de branch met een gewone `git push`.

Op GitHub doet de knop **Update branch** hetzelfde: een merge van main in de branch.

## Zo rebase je de branch op main

![De branch rebasen op main. Twee rijen: main en feat-K12. De oude commit is een open ring. De nieuwe kopie staat na de laatste commit van main.](../img/git-bijwerken-rebase.svg "Rebase: de commit van de branch wordt een nieuwe commit na de laatste commit van main.")

Het diagram toont main en feat-K12 als rijen. De oude commit "stap 1 (oud)" is een open stippelring: die valt weg. Na de nieuwe commit op main staat "stap 1 (nieuw)". Dat is dezelfde wijziging als nieuwe commit.

1. Controleer dat de branch van jou alleen is en nog niet gepusht. Is hij gepusht, merge dan main in de branch.
2. Haal de laatste stand op: `git fetch origin`.
3. Rebase je branch: `git rebase origin/main`.
4. Optioneel: los conflicten op per commit, en ga verder met `git rebase --continue`.
5. Draai de tests.
6. Push de branch met een gewone `git push`.

## Een herschreven branch pushen

Na een rebase heeft je branch nieuwe commits. Een push van zo'n herschreven branch vraagt extra zorg. Lees daarom eerst deze regels.

Een force push vervangt de branch op de server door jouw versie. Daarbij kunnen commits van een ander verloren gaan.

- De agent doet nooit een force push. Na een push werkt de agent de branch alleen bij met een merge.
- Als persoon mag je een herschreven eigen branch alleen pushen zolang er geen pull request open is. Ook mag niemand anders op die branch bouwen. Gebruik dan nooit `--force`.
- Gebruik `git push --force-with-lease --force-if-includes`. Met `--force-with-lease` mislukt de push als iemand anders de branch intussen veranderde.
- Sommige programma's halen op de achtergrond de laatste stand van de server op: een fetch. Dan denkt git dat je de wijzigingen van de ander al kent, en houdt `--force-with-lease` de push niet meer tegen. `--force-if-includes` controleert daarom ook dat die wijzigingen echt in jouw branch zitten.
- Doe nooit een force push naar main of een [releasebranch](../naslag/begrippen.md#releasebranch). De git-server weigert dat op een beschermde branch: een branch met [branchbeveiliging](../naslag/begrippen.md#branchbeveiliging).

<details>
<summary>Waarom merge na de push?</summary>

Een merge herschrijft niets, dus niemand verliest werk. In deze werkprocessen komt een item met een [squash](../naslag/begrippen.md#squash) op main. Squash maakt van alle commits van de branch één nieuwe commit. De merge commit uit de branch komt dus niet apart op main.

</details>

## Terugdraaien

- Stopt een merge met een conflict? Typ `git merge --abort`. Git probeert de stand van voor de merge terug te zetten.
- Stopt een rebase met een conflict? Typ `git rebase --abort`. De branch gaat terug naar de stand van voor de rebase.
- Is de merge of rebase klaar, maar niet goed, en nog niet gepusht? Typ dan direct `git reset --hard ORIG_HEAD`. Git zet ORIG_HEAD bij de start op de oude laatste commit van je branch.
- Is een merge al gepusht? Laat hem staan. De squash naar main neemt de merge commit niet mee.

> **Let op**
>
> `git reset --hard` gooit wijzigingen weg die nog niet in een commit staan.

## Controleren of het werkt

- `git log --oneline origin/main..HEAD` toont alleen de commits van je item.
- De pull request meldt geen conflict met main.

Bronnen:

- [git-scm.com, git merge](https://git-scm.com/docs/git-merge)
- [git-scm.com, git rebase](https://git-scm.com/docs/git-rebase)
- [git-scm.com, git push](https://git-scm.com/docs/git-push)
- [GitHub Docs, Keeping your pull request in sync](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch)
- [Microsoft Learn, Squash merge](https://learn.microsoft.com/en-us/azure/devops/repos/git/merging-with-squash)
- [Atlassian, Merging vs. rebasing](https://www.atlassian.com/git/tutorials/merging-vs-rebasing)
- [Pro Git, Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)
- [GitHub Docs, About Git rebase](https://docs.github.com/en/get-started/using-git/about-git-rebase)
- Ontwerp van de werkprocessen: de git-regels per werkproces. Ook het besluit van de eigenaar van de werkprocessen over het bijwerken van een branch.

## Lees verder

- [Een integratiemethode kiezen](integratiemethode.md)
- [Met worktrees parallel werken](worktrees.md)
