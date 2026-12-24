---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een integratiemethode kiezen
---

# Een integratiemethode kiezen

> **In het kort**
>
> * Wie: de [developer](../naslag/begrippen.md#developer) die de [pull request](../naslag/begrippen.md#pull-request) samenvoegt, en de [reviewer](../naslag/begrippen.md#reviewer).
> * Wanneer: bij elke samenvoeging, en bij een fix voor een releasebranch: een branch voor één versie die in productie staat.
> * Standaard: squash voor één item. Een lange of gedeelde branch krijgt een merge commit: een commit met twee ouders.
> * Wat je nodig hebt: het recht om samen te voegen op de git-server.
> * Resultaat: main heeft de geschiedenis die bij de situatie past.

Elke keer dat je een pull request samenvoegt, kies je hoe het werk op [main](../naslag/begrippen.md#main) komt. Die keuze bepaalt wat je later in de geschiedenis terugvindt. Op deze pagina zie je welke methode bij welke situatie past.

Een integratiemethode is de manier waarop werk van een branch op een andere branch komt. De methode beantwoordt één vraag: hoe ziet de geschiedenis van main eruit na de samenvoeging?

Eerst de methoden in het kort. Een merge commit is een commit met twee ouders. Dat zijn de vorige commit van main en de laatste commit van de branch.

Squash voegt alle commits van een branch samen tot één commit. Rebase zet commits opnieuw neer op een andere basis, als nieuwe commits. Fast-forward maakt geen nieuwe commit: main schuift op naar de laatste commit van de branch. Cherry-pick kopieert een commit naar een andere branch. Een revert maakt een eerdere commit ongedaan met een nieuwe commit.

Twee woorden komen nog terug. Een terug-merge brengt de fixes van een releasebranch terug naar main. Een lineaire geschiedenis is één rij commits zonder merge commits. De optie `-x` bij cherry-pick lees je onder [Zo kies je de methode](#zo-kies-je-de-methode).

## De methoden naast elkaar

De tabel zet de zes methoden naast elkaar. Je ziet wat main krijgt, en wanneer je de methode wel of niet gebruikt.

| Methode | Wat main krijgt | Gebruik als | Gebruik niet als |
|---|---|---|---|
| Squash | Eén nieuwe commit zonder tweede ouder | Eén item komt uit één korte branch | De branch lang leeft, of meer mensen werken erop |
| Merge commit | Alle commits van de branch, plus één merge commit met twee ouders | Een lange of gedeelde branch terugkomt, of een terug-merge | Het beleid een lineaire main eist |
| Rebase-and-merge | Elke commit van de branch als nieuwe commit, zonder merge commit | Elke commit apart op een lineaire main moet komen | Het beleid ondertekende commits eist |
| Fast-forward | Geen nieuwe commit: de branch schuift op naar de laatste commit | Een branch zonder eigen commits main moet volgen | De branch eigen commits heeft |
| Cherry-pick met `-x` | Een kopie van één commit als nieuwe commit | Een fix van main naar een releasebranch moet | Een hele branch moet samenkomen (zie de noot) |
| Revert | Een nieuwe commit die een eerdere commit ongedaan maakt | Een gemergde wijziging terug moet op een gedeelde branch | Dezelfde branch later opnieuw moet mergen |

Noot bij cherry-pick: dit volgt uit de werking. Cherry-pick kopieert commit voor commit, en geen branch als geheel.

Squash en de merge commit zijn de standaard in deze werkprocessen. Daarom lees je die twee hierna uitgebreider.

## Squash: één commit per item

![Squash merge. Twee rijen: main en feat-K12. Drie stippen op feat-K12 gaan met een stippellijn naar één stip op main met het label squash.](../img/git-squash.svg "Squash: drie commits van de branch worden één commit op main.")

Het diagram toont twee branches als rijen: main bovenaan en feat-K12 eronder. De tijd loopt van links naar rechts. Op feat-K12 staan drie commits. Een stippellijn gaat van de laatste commit naar één nieuwe commit op main met het label "squash: pull request". De stippellijn betekent: geen tweede ouder.

- Main krijgt één commit per item. De tussencommits zoals "test gerepareerd" komen niet op main.
- De commits van de branch staan daarna alleen nog in de pull request. Je verliest wie welke commit maakte en wanneer.
- Werk niet door op een branch na een squash. Git ziet de oude commits van de branch niet als verwerkt, want main kreeg een nieuwe commit. Merge je de branch later nog eens, dan kunnen die oude commits terugkomen als conflicten.
- Gebruik squash niet voor een branch die lang leeft.

## Merge commit: alle commits blijven

![Merge commit. Twee rijen: main en release/v1.4. Twee commits van release/v1.4 komen samen in een dubbele ring op main.](../img/git-merge-commit.svg "Merge commit: alle commits blijven, en er komt één commit met twee ouders bij.")

Het diagram toont main en release/v1.4 als rijen. Op release/v1.4 staan twee fixes. Een doorgetrokken lijn gaat van de laatste fix naar een dubbele ring op main. De dubbele ring is de merge commit met twee ouders. Het label is "merge commit: pull request".

- Alle commits van de branch blijven bestaan. Je ziet later nog dat de branch er was.
- Gebruik de optie `--no-ff`. Dan maakt git altijd een merge commit, ook als een fast-forward kan.
- Een revert van een merge commit vraagt `git revert -m 1`. De optie `-m 1` zegt dat main de eerste ouder is: git draait de wijzigingen van de branch terug. Lees [Een wijziging terugdraaien](terugdraaien.md).

## Zo kies je de methode

Nu je squash en de merge commit kent, kies je de methode voor jouw samenvoeging.

1. Bepaal wat er samenkomt: één item, een lange of gedeelde branch, of een fix voor een releasebranch.
2. Komt één item uit één korte branch? Kies squash in de pull request.
3. Komt een lange of gedeelde branch terug, of een terug-merge van een release? Kies een merge commit.
4. Moet een fix van main naar een releasebranch? Zet de fix eerst op main. Laat de agent daarna een tweede pull request openen met `git cherry-pick -x <commit>` op de releasebranch.
5. Moet een gemergde wijziging terug? Open een revert als nieuwe pull request. Lees [Een wijziging terugdraaien](terugdraaien.md).

De optie `-x` zet de commit-id van het origineel in de boodschap van de kopie. Zo zie je later waar de fix vandaan komt.

## Andere gevallen

Soms past squash of een merge commit niet. Dit zijn de andere gevallen.

- **Rebase-and-merge.** GitHub schrijft de commits opnieuw. Elke commit krijgt een nieuwe id, en GitHub staat erin als degene die de commit vastlegde. In deze werkprocessen is dit geen standaard.
- **Fast-forward.** Dit kan alleen als de doelbranch niet is afgeweken. In deze werkprocessen is een release een tag op main, geen eigen branch. Er is dus geen branch die main zo volgt.
- **Een lineaire main.** Eist je beleid een lineaire geschiedenis? Dan blokkeert de git-server een merge commit. Gebruik dan squash of rebase-and-merge.

## Ondertekende commits

Een ondertekende commit draagt een digitale handtekening van de maker. In deze werkprocessen zijn ondertekende commits niet verplicht.

Eist een eigenaar ze toch, dan valt rebase-and-merge op GitHub af. GitHub schrijft dan nieuwe commits, maar heeft de sleutel van de maker niet. Squash blijft mogelijk: GitHub ondertekent de squash-commit zelf.

## Terugdraaien

- Een samenvoeging op main draai je terug met een revert, als nieuwe pull request. Lees [Een wijziging terugdraaien](terugdraaien.md).
- Koos je de verkeerde methode in `.claude/process.json`? Dat bestand bevat de instellingen van je werkproces. De [wizard](../naslag/begrippen.md#wizard) maakt het. Zet de oude waarde terug met een nieuwe pull request.

## Controleren of het werkt

1. Open in de repository het bestand `.claude/process.json` en zoek het blok `git`.
2. Controleer de manier van samenvoegen: `squash`.
3. Bekijk `git log --oneline main`. Na een squash staat er één regel per item.

Bronnen:

- [git-scm.com, git merge](https://git-scm.com/docs/git-merge)
- [git-scm.com, git cherry-pick](https://git-scm.com/docs/git-cherry-pick)
- [git-scm.com, git revert](https://git-scm.com/docs/git-revert)
- [GitHub Docs, About merge methods on GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)
- [GitHub Docs, About pull request merges](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges)
- [GitHub Docs, About commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification)
- [GitHub Docs, About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitLab Docs, Merge methods](https://docs.gitlab.com/user/project/merge_requests/methods/)
- [GitLab Docs, Squash and merge](https://docs.gitlab.com/user/project/merge_requests/squash_and_merge/)
- [Microsoft Learn, Squash merge](https://learn.microsoft.com/en-us/azure/devops/repos/git/merging-with-squash)
- [Driessen, A successful Git branching model](https://nvie.com/posts/a-successful-git-branching-model/)
- Ontwerp van de werkprocessen: de git-regels per werkproces. Ook de besluiten van de eigenaar van de werkprocessen over de integratiemethode en ondertekende commits.

## Lees verder

- [Een branch bijwerken](branch-bijwerken.md)
- [Een wijziging terugdraaien](terugdraaien.md)
- [Git in de werkprocessen](overzicht.md)
