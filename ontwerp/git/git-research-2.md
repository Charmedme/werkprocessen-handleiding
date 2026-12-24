# Git-werkwijze: onderzoek ronde 2 (integratiemethoden, worktrees, flows per methode en proces, voorstel sectie "Git")

Datum: 2026-12-20. Auteur: onderzoeksagent (werkmap, geen wijziging in de repository). Status: voorstel voor de eigenaar.
Leest: git/git-flows.md [GF], common/common.md [COM], process.md van kanban [K], scrum-ai [SCR], scrumban [SB], agile [AG], autonomous [AU], manual/nl (howto/git-werkwijze-kiezen.md, howto/hotfix.md, howto/bug-melden.md, 03-de-overdracht.md, specs/hotfix.json).
Sterkte: PRIMARY (officiële doc/spec), EVIDENCE (studie/meting), PRACTICE (veel gebruikte gids), OPINION (één auteur). AFLEIDING = eigen gevolgtrekking uit genoemde bronnen, geen quote; staat ook in lijst U. Elke bron: URL, datum van de pagina, korte quote. Geen bron = lijst U (UNVERIFIED). GF-bronnen [G..] zijn in git-flows.md uitgewerkt en hier niet herhaald.

## 0. Bronnen (opgehaald op 2026-12-20)

| Id | Bron | Datum/versie | Quote | Sterkte |
|---|---|---|---|---|
| S1 | https://git-scm.com/docs/git-merge | 2.54.0 (2026-04-20) | "With --no-ff, create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward." / --squash: "do not actually make a commit, move the HEAD, or record $GIT_DIR/MERGE_HEAD" / --ff-only: "refuse to merge and exit with a non-zero status" | PRIMARY |
| S2 | https://git-scm.com/docs/git-rebase | 2.54.0 | "Rebasing (or any other form of rewriting) a branch that others have based work on is a bad idea: anyone downstream of it is forced to manually fix their history." / "This ensures that the entire history of the rebased branch is composed of new commits." | PRIMARY |
| S3 | https://git-scm.com/docs/git-push | 2.55.0 (2026-06-29) | --force-with-lease: "overrides this restriction if the current value of the remote ref is the expected value. git push fails otherwise." / --force: "can cause the remote repository to lose commits" / lease "trivially defeated if some background process is updating refs" (fix: --force-if-includes) | PRIMARY |
| S4 | https://git-scm.com/docs/git-cherry-pick | 2.56.0 (2026-09-28) | "apply the change each one introduces, recording a new commit for each." / -x: "If ... cherry-picking between two publicly visible branches (e.g. backporting a fix to a maintenance branch ...) adding this information can be useful." | PRIMARY |
| S5 | https://git-scm.com/docs/git-revert | 2.54.0 | "record some new commits that record them" / merge: "Usually you cannot revert a merge because you do not know which side of the merge should be considered the mainline." (-m 1) / "Reverting a merge commit declares that you will never want the tree changes brought in by the merge." | PRIMARY |
| S6 | https://git-scm.com/docs/git-bisect | 2.56.0 | --first-parent: "the merge commit will be identified as introduction of the bug and its ancestors will be ignored" / "useful in avoiding false positives when a merged branch contained broken or non-buildable commits" | PRIMARY |
| S7 | https://git-scm.com/docs/git-worktree | 2.56.0 | "check out more than one branch at a time" / add "refuses ... when <commit-ish> is a branch name and is already checked out by another worktree" / remove: "Only clean worktrees (no untracked files and no modification in tracked files) can be removed." / prune: "Remove worktree information ... for worktrees whose working trees are missing." / "Multiple checkout in general is still experimental" | PRIMARY |
| S8 | https://github.com/git/git/blob/HEAD/Documentation/howto/revert-a-faulty-merge.adoc | geen datum (HEAD) | "none of the changes made in A or B will be in the result, because they were reverted by W." / "do not 'revert of revert' blindly without thinking" | PRIMARY |
| S9 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github | geen datum | squash: "You lose information about when specific changes were originally made and who authored the squashed commits." / rebase: "re-writes the commit history on the base branch with new commits" / "Always updates the committer information and creates new commit SHAs." / "without commit signature verification" | PRIMARY |
| S10 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges | geen datum | "is merged using the --no-ff option" (merge commit) / "Combines all commits in the pull request into a single commit on the base branch." | PRIMARY |
| S11 | https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification | geen datum | "GitHub doesn't have access to the committer's private signing keys, so it can't sign the commit on the user's behalf." (rebase and merge) | PRIMARY |
| S12 | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | geen datum | "Enforcing a linear commit history prevents collaborators from pushing merge commits to the branch." / strict: "The branch must be up to date with the base branch before merging." | PRIMARY |
| S13 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch | geen datum | "Update branch" = merge (merge commit); "Update with rebase": "Rebasing creates a linear history without a merge commit." | PRIMARY |
| S14 | https://docs.gitlab.com/user/project/merge_requests/methods/ | geen datum | "By default, GitLab creates a merge commit" / semi-linear: "the branch is only merged if a fast-forward merge is possible" / "retain a linear Git history without creating merge commits" | PRIMARY |
| S15 | https://docs.gitlab.com/user/project/merge_requests/squash_and_merge/ | geen datum | "You should not squash and merge long-running branches." / "Squash and merge combines multiple small commits into a single meaningful commit." | PRIMARY |
| S16 | https://learn.microsoft.com/en-us/azure/devops/repos/git/merging-with-squash | 2026-05-07 | "squash merge gives you just the file changes, and a regular merge gives you the file changes and the commit history." / "The commit history of a main branch updated with squash merges has one commit for each merged branch." / "it's a good practice to delete the source branch" | PRIMARY |
| S17 | https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies | 2026-11-09 | merge types: "Basic merge (no fast-forward)", "Squash merge", "Rebase and fast-forward", "Rebase with merge commit" | PRIMARY |
| S18 | https://learn.microsoft.com/en-us/azure/devops/repos/git/git-branching-guidance | 2026-05-07 | "Use cherry-picking instead of merging so that you have exact control over which commits are ported back to the main branch." / release branch "isn't merged back into the main branch in a pull request" / "Use feature branches for all new features and bug fixes." | PRIMARY |
| S19 | https://learn.microsoft.com/en-us/azure/devops/repos/git/forks | 2026-05-07 | "If your repo has a large number of casual or infrequent committers ... we recommend the forking workflow." / "For a small team of 2-5 developers, a forking workflow might not be necessary" | PRIMARY |
| S20 | https://www.atlassian.com/git/tutorials/merging-vs-rebasing | gepubliceerd 2025-12-15, gewijzigd 2026-12-17 | the golden rule of git rebase: "never use it on public branches" (quote uit samenvatting van de pagina, niet letterlijk gecontroleerd) / bij een open PR adviseert de pagina merge in plaats van rebase (parafrase) / "Merging is nice because it's a non-destructive operation." | PRACTICE |
| S21 | https://git-scm.com/book/en/v2/Git-Branching-Rebasing | geen datum | "Do not rebase commits that exist outside your repository and that people may have based work on." / "rebase local changes before pushing to clean up your work, but never rebase anything that you've pushed somewhere." | PRIMARY (Pro Git) |
| S22 | https://docs.github.com/en/get-started/using-git/about-git-rebase | geen datum | "considered bad practice to rebase commits when you've already pushed to a repository" | PRIMARY |
| S23 | https://trunkbaseddevelopment.com/ (+ /branch-for-release/, /short-lived-feature-branches/, /continuous-review/) | geen datum, (c) 2017-2026 | "fix it there with a test, watch that be verified by the CI server, then cherry-pick that to the release branch" / "CD teams do not do release branches" / "the branch should only last a couple of days" / "Some teams have a policy in favor of or against squash/rebase." / "a co-author reviewing their own work is not a review" | PRIMARY (site van Hammant); PRACTICE voor squash |
| S24 | https://docs.github.com/en/get-started/using-github/github-flow | geen datum | "Create a branch" ... "Once your pull request is approved, merge your pull request." / "After you merge your pull request, delete your branch." (de pagina noemt geen hotfix en geen deploy) | PRIMARY |
| S25 | https://docs.gitlab.com/user/project/repository/branches/strategies/ | geen datum | "The main branch is your production branch." / long-lived release branches: "If undefined and unenforced, every change becomes a hotfix." | PRIMARY |
| S26 | https://about.gitlab.com/topics/version-control/what-is-gitlab-flow/ | geen datum | "when main is ready to deploy, merged into production and released" (samenvatting) / pre-production branches "from main to test, test to acceptance, and acceptance to production" | PRIMARY (vendor) |
| S27 | https://nvie.com/posts/a-successful-git-branching-model/ | 2010-01-05, reflectie 2020-03-05 | "Hotfix branches are created from the master branch." / "when a release branch currently exists, the hotfix changes need to be merged into that release branch" / --no-ff "avoids losing information about the historical existence of a feature branch" / "for continuous delivery ... a much simpler workflow" | PRIMARY (model), OPINION (advies) |
| S28 | https://www.endoflineblog.com/oneflow-a-git-branching-model-and-workflow | 2017-04-30 | "Hotfix branches are cut from the commit that the latest version tag points to." / "the choice of the feature branch integration method is immaterial as far as the workflow is concerned" (auteur kiest rebase) / "Reverting the entire feature requires reverting only one commit (the merge commit)." | PRIMARY (model), OPINION |
| S29 | https://martinfowler.com/articles/branching-patterns.html | 2020-05-28 | "A branch to capture work to fix an urgent production defect." (Hotfix Branch) / "Developers integrate their work by pulling from mainline, merging, and - if healthy - pushing back into mainline" | PRACTICE |
| S30 | https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow | gewijzigd 2026-12-17 | "Hotfix branches are a lot like release branches and feature branches except they're based on main instead of develop" | PRACTICE |
| S31 | https://dora.dev/capabilities/trunk-based-development/ | geen datum | "Have three or fewer active branches" / "Merge branches to trunk at least once a day." / "Don't have code freezes and don't have integration phases." | EVIDENCE |
| S32 | https://dora.dev/capabilities/working-in-small-batches/ | geen datum | "predicts software delivery performance and organizational performance" / small batches are a countermeasure to AI-related instability | EVIDENCE |
| S33 | https://dora.dev/capabilities/version-control/ | 2026-01-12 | "teams can roll back to a previously verified working state quickly and reliably" / "small, frequent commits at every clean state" | EVIDENCE |
| S34 | https://code.claude.com/docs/en/worktrees.md | geen datum (v2.1.x-notities) | zie sectie 2 | PRIMARY (vendor) |
| S35 | https://code.claude.com/docs/en/sub-agents.md | geen datum | isolation: worktree: "Claude Code can remove the worktree if the subagent makes no changes" / "branches from your default branch rather than the parent session's HEAD" | PRIMARY |
| S36 | https://code.claude.com/docs/en/agent-teams.md | geen datum | "For sequential tasks, same-file edits, or work with many dependencies, a single session or subagents are more effective." | PRIMARY |
| S37 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork | geen datum | "git fetch upstream" then "Merge the changes from the upstream default branch into your local default branch." | PRIMARY |
| S38 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request | geen datum | "Reverting a merged pull request creates a new pull request that reverts the original merge commit." | PRIMARY |
| S39 | https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes | geen datum | "Automatically generated release notes include a list of merged pull requests" | PRIMARY |
| S40 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/checking-out-pull-requests-locally | geen datum | "gh pr checkout PULL-REQUEST" / "git fetch origin pull/ID/head:BRANCH_NAME" | PRIMARY |
| S41 | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks | geen datum | "Forks are repositories that start as copies of another repository, called the upstream repository." | PRIMARY |
| G15 | Thomson, Release Flow, 2018-04-19 (uit GF) | | "When we need to bring hotfixes into production, we cherry-pick those changes from master into the release branch." | PRIMARY |

## 1. Integratiemethoden: wat doen ze, wanneer wel en niet

Vuistregel voor de lezer: een methode beantwoordt één vraag: "hoe ziet de geschiedenis van main eruit nadat dit werk is binnengekomen?"

### 1.1 Methoden naast elkaar

| Methode | Wat het met de geschiedenis doet | Gebruik wanneer | Niet gebruiken wanneer | Bisect | Revert | Release notes | Ondertekende commits |
|---|---|---|---|---|---|---|---|
| Merge commit (--no-ff) | Alle commits van de branch blijven; er komt een merge commit bij met twee ouders [S1; S10 "is merged using the --no-ff option"] | Lange branches (release, develop); de branchstructuur moet zichtbaar blijven [S27 "avoids losing information about the historical existence of a feature branch"]; terug-merge van hotfix of release | Je wilt een lineaire main (S12 linear history blokkeert merge commits) | Alle tussencommits zijn testbaar; kapotte tussencommits geven valse treffers, dus --first-parent [S6] | Eén revert, maar met -m 1 [S5]; daarna kan de branch niet "gewoon" opnieuw mergen [S5, S8] | PR-lijst werkt [S39]; git log geeft veel ruis (AFLEIDING S16) | Ondertekening van jouw commits blijft bestaan (AFLEIDING: commits blijven ongewijzigd, S9 noemt alleen rebase als wijziging); de merge commit zelf: zie U4 |
| Squash merge | Alle commits worden één nieuwe commit zonder tweede ouder [S1 --squash; S10]; auteur en tijd van de oorspronkelijke commits gaan verloren [S9] | Korte branch van één item; tussencommits ("wip", "fix typo") zijn ruis [S15 "combines multiple small commits into a single meaningful commit"]; "one commit for each merged branch" [S16] | Lange branches: "You should not squash and merge long-running branches." [S15]; als je met dezelfde branch doorwerkt: gesquashte commits kunnen terugkomen en conflicten geven [S9]; branches die op elkaar bouwen (gestapelde PR's) (AFLEIDING S9, S15) | Eén commit per item: bisect vindt de PR, niet de regel erbinnen (AFLEIDING S6+S16); nooit kapotte tussencommits op main | Eén commit terugdraaien, zonder -m (AFLEIDING S5+S16; GF G34) | Eén regel per item in git log (AFLEIDING S16); PR-lijst werkt ook [S39] | GitHub ondertekent de squash-commit zelf; een niet-ondertekende commit in de branch kan een vereiste "signed commits" toch blokkeren [S12] |
| Rebase-and-merge | De commits van de PR worden herschreven en lineair op main gezet; nieuwe SHA's, nieuwe committer, geen merge commit [S9; S10] | Je wilt elke commit apart bewaren (bijvoorbeeld refactor, daarna feature) én een lineaire main; elke commit is groen | Je eist ondertekende commits: GitHub kan niet voor je tekenen [S9, S11]; teams die op de PR-SHA vertrouwen (de SHA verandert [S9]) | Elke commit testbaar; kapotte tussencommits zijn je eigen risico [S6] | Per commit; een heel item = meerdere reverts of een reeks (AFLEIDING S5) | PR-lijst werkt [S39] | Geen verificatie bij rebase and merge [S9, S11] |
| Fast-forward | Geen nieuwe commit; de branchwijzer schuift op [S1] | Promoveren zonder eigen werk: main naar productie-branch (GitLab flow) [S26]; "semi-linear": FF alleen als main niet is afgeweken [S14] | De branch is afgeweken van main: dan kan het niet [S1 --ff-only: "refuse to merge"] | Alle commits blijven | Per commit | n.v.t. | Ongewijzigd (geen nieuwe commit, S1) |
| Cherry-pick | Kopieert één of meer commits als nieuwe commits op een andere branch [S4] | Fix naar een releasebranch brengen (backport) [S4 -x; S23; S18; G15] | Als vervanging voor een merge van een hele branch (AFLEIDING S4) | De kopie heeft een eigen SHA; -x zet de verwijzing in de boodschap [S4] | Los van het origineel | Fix staat twee keer in het log | Nieuwe commit, dus nieuwe handtekening nodig (AFLEIDING S4) |
| Revert | Nieuwe commit die het effect van een eerdere commit ongedaan maakt; de geschiedenis blijft [S5] | Een gemergde wijziging terugdraaien op een gedeelde branch [S5; S38; S20, parafrase: kies een niet-destructieve aanpak zoals revert] | Je wilt dat de branch later opnieuw mergt zonder "revert van de revert" [S5, S8] | De revert is zelf een commit | n.v.t. | Staat als eigen regel | Nieuwe commit |

Meer over revert van een merge. Na een revert van een merge brengt een nieuwe merge van dezelfde branch alleen wijzigingen mee die nog niet in de oorspronkelijke merge zaten [S5]. Twee uitwegen: de revert zelf terugdraaien ("revert van de revert") als de fix op dezelfde branch bijkomt [S8], of de branch opnieuw opbouwen met nieuwe commits [S8]. [GF R6] kiest het tweede: "het werk komt terug als nieuw item en nieuwe branch".

### 1.2 Een branch bijwerken met main

| Optie | Effect | Wanneer | Bron |
|---|---|---|---|
| Main in de branch mergen | Merge commit in de branch; niets wordt herschreven | Branch is gedeeld, of de PR staat open; werk samen met anderen of met agents op dezelfde branch | S20 "Merging is nice because it's a non-destructive operation"; S2 |
| Branch op main rebasen | Alle commits van de branch worden nieuwe commits; lineair [S2, S13] | Eigen branch, nog niet gepusht of nog niemand anders erop gebouwd | S21 "rebase local changes before pushing to clean up your work, but never rebase anything that you've pushed somewhere" |
| GitHub "Update branch" | Merge of "Update with rebase" via de knop [S13] | Geen conflicten; niet beschikbaar als de head-branch beschermd is [S13] | S13 |

De regel voor gedeelde branches: herschrijf geen commits waar anderen op bouwen [S2 "a bad idea"; S21; S22 "considered bad practice to rebase commits when you've already pushed"; S20 "never use it on public branches"]. Atlassian rekent een branch met een open PR als openbaar [S20]. Atlassian en Pro Git zijn voorzichtig; Pro Git: "it's not that simple" en "every team and every project is different" [S21] (geen winnaar). Trunk-based: "Some teams have a policy in favor of or against squash/rebase" [S23]; de site schrijft de methode dus niet voor.
AFLEIDING (S16, S2): bij squash-merge verdwijnen de merge commits van de branch bij het samenvoegen. Dan is "main in de branch mergen" onschadelijk voor main en is rebase geen vereiste.

--force-with-lease. Na een rebase moet je pushen met herschreven geschiedenis. Gebruik --force-with-lease, niet --force: de push mislukt als iemand anders de branch in de tussentijd verplaatste [S3]. Zwak punt: een fetch op de achtergrond kan de controle omzeilen; voeg --force-if-includes toe [S3]. Nooit op main of een releasebranch: de servers weigeren een force push op beschermde branches (GF/WIZ C10 [G25]; DESIGN).

### 1.3 Terug-mergen van release- en hotfixbranches

| Methode | Hotfix of release terug naar | Hoe | Bron |
|---|---|---|---|
| Git flow | main én develop; of, als er een release-branch bestaat, naar die release-branch | merge (--no-ff) | S27, S30 |
| OneFlow | release-branch wordt in main gemerged "to be versioned permanently"; hotfix van de laatste versietag, daarna in main (of release-branch) | merge | S28 |
| Release Flow / Azure | niet terug-mergen; fix eerst in main, dan cherry-pick naar de releasebranch; de releasebranch wordt niet teruggemerged | cherry-pick | S18, G15 |
| Trunk-based | zelfde: fix op trunk met test, daarna cherry-pick naar de releasebranch, "never the other way" (GF G4) | cherry-pick | S23 |
| GitHub flow | geen releasebranch; hotfix = gewone PR [S24 noemt geen hotfix] | squash of merge | S24 |

Waarom "fix eerst in main": "Merging the release branch into the main branch can bring over release-specific changes you don't want in the main branch." [S18].

### 1.4 Beslistabel: situatie -> actie

| # | Situatie | Actie | Reden/bron |
|---|---|---|---|
| 1 | Een item (feature, bug, chore) uit één korte branch naar main | Squash merge | één commit per item [S16]; ruis weg [S15]; bevestigd door [GF 1.2] |
| 2 | Branch bevat een paar commits die los betekenis houden en elke commit is groen | Rebase-and-merge, of merge commit als ondertekening nodig is | S9, S11 |
| 3 | Lange of gedeelde branch (develop, release) naar main | Merge commit (--no-ff), nooit squash | S15; S27 |
| 4 | Hotfix of release terug naar develop (git flow) | Merge commit (--no-ff) | S27 |
| 5 | Fix van main naar een releasebranch | Cherry-pick -x, met een eigen PR | S4 (-x voor backports); S18 |
| 6 | Eigen branch is achter op main, nog niet gepusht | Rebase op main | S21 |
| 7 | Branch heeft een open PR of anderen werken erop | Main in de branch mergen; niet rebasen | S20; S2 |
| 8 | Je hebt gerebased en moet de eigen branch pushen | --force-with-lease (+ --force-if-includes) | S3 |
| 9 | Gemergde wijziging moet terug (productie kapot) | Revert als nieuwe PR; bij een merge commit -m 1 | S5, S38 |
| 10 | Zelfde branch opnieuw mergen na een revert | Revert van de revert, of nieuwe branch met nieuwe commits | S5, S8 |
| 11 | Productie-branch of omgevingsbranch moet main volgen zonder eigen commits | Fast-forward (--ff-only) | S1, S14; keuze voor ff-only is DESIGN |
| 12 | Beleid eist een lineaire main | Squash of rebase-and-merge; "Require linear history" aanzetten | S12 |
| 13 | Beleid eist ondertekende commits | Squash of merge commit via het web; niet rebase-and-merge | S9, S11, S12 |
| 14 | Bug zoeken in een geschiedenis met merge commits | git bisect --first-parent | S6 |
| 15 | Fork van een externe bijdrager | Fork + PR; maintainers squashen; fork bijwerken met fetch upstream + merge | S19, S37, S41 |
| 16 | Twee PR's raken dezelfde regels en je werkt met meerdere agents | Eerst de ene mergen, de andere bijwerken met main (merge) | AFLEIDING S36 ("same-file edits")+S2 |

Antwoord op de eigenaarsvraag "samenvoegen is altijd squash": nee, niet altijd. Squash is de standaard voor één kort item (rij 1). Rij 3, 4, 5, 10 en 11 laten zien wanneer een andere methode hoort. Open beslissing O1.

## 2. Worktrees

### 2.1 Wat het is en de commando's
"A git repository can support multiple working trees, allowing you to check out more than one branch at a time." Alles behalve per-worktree-bestanden (HEAD, index) wordt gedeeld [S7]. Refs onder refs/ zijn gedeeld [S7]. Eén repository, meerdere mappen.

| Commando | Doel | Bron |
|---|---|---|
| `git worktree add -b <nieuwe-branch> <pad> <start>` | map aanmaken met nieuwe branch (voorbeeld in S7: `git worktree add -b emergency-fix ../temp master`) | S7 |
| `git worktree list` | toont pad, revisie, branch, "locked", "prunable" | S7 |
| `git worktree remove <pad>` | verwijdert; weigert bij ongecommitte wijzigingen of untracked bestanden; `--force` om te overrulen | S7 |
| `git worktree prune` | ruimt administratie op van worktrees waarvan de map weg is | S7 |
| `git worktree lock / unlock` | tegen automatisch opruimen en verplaatsen (bijvoorbeeld een netwerkschijf) | S7 |

### 2.2 Grenzen
- Een branch is maar in één worktree tegelijk uitgecheckt: add weigert dat [S7].
- Een worktree is een nieuwe checkout. Niet-gevolgde bestanden zoals .env ontbreken; installeer dependencies in elke worktree zelf [S34 "A worktree is a fresh checkout, so initialize your development environment there"; ".env ... are not present"].
- Verwijderen: alleen schone worktrees zonder untracked bestanden [S7]. Handmatig wissen laat administratie achter; gebruik prune [S7].
- Submodules: "support for submodules is incomplete" en meerdere checkouts van een superproject worden afgeraden [S7].
- Poorten (twee dev-servers op dezelfde poort), gedeelde databases en caches: geen bron gevonden (U1).
- Wijzigingen van de gedeelde repository (branches, tags, stash) zijn in alle worktrees zichtbaar [S7: refs gedeeld].

### 2.3 Gebruiksgevallen
1. Hotfix terwijl een feature loopt: worktree vanaf de productietag of origin/main; geen stash nodig. [S7 voorbeeld "emergency-fix"].
2. PR lokaal reviewen: haal de PR op (`gh pr checkout <nr>` of `git fetch origin pull/ID/head:BRANCH` [S40]) in een eigen worktree, zodat je eigen werk niet verschuift. (Combinatie is AFLEIDING S7+S40.) Claude Code: `claude --worktree "#1234"` haalt pull/<nr>/head op en maakt .claude/worktrees/pr-<nr> [S34].
3. Parallelle AI-agents: elk een eigen worktree, zodat bewerkingen niet botsen [S34: "so one session can build a feature while a second fixes a bug"].

### 2.4 Claude Code [S34, S35, S36]
- `claude --worktree <naam>`: map .claude/worktrees/<naam>/, nieuwe branch worktree-<naam>, vertrekpunt de default-branch op de remote ("fresh"); instelling worktree.baseRef = "head" start van lokale HEAD; je kunt geen branchnaam instellen [S34].
- Voeg .claude/worktrees/ toe aan .gitignore [S34 TIP].
- .worktreeinclude (gitignore-syntaxis) kopieert gitignored bestanden zoals .env mee [S34].
- Opruimen bij afsluiten van een interactieve sessie: schone worktree zonder naam wordt automatisch met branch verwijderd; met naam: vraag; met werk erin: vraag "keep or remove"; gitignored bestanden tellen niet mee: "you can lose them at exit" [S34]. Met -p geen opruimen, de lock blijft staan [S34].
- Subagents: `isolation: worktree`; schoon en zonder nieuwe commits: kan direct verwijderd; anders blijft de worktree tot de periodieke sweep (ouder dan cleanupPeriodDays; blijft staan bij ongepusht werk) [S34, S35]. Claude Code zet een `git worktree lock` op worktrees die het zelf maakte [S34].
- "For sequential tasks, same-file edits, or work with many dependencies, a single session or subagents are more effective." [S36] (over agent teams).
- Een worktree met `git worktree add` buiten .claude/worktrees/ wordt niet door de sweep opgeruimd [S34].

### 2.5 Veilige procedure (5 regels)
1. `git fetch origin`, dan `git worktree add -b hotfix/<key>-<slug> ../<repo>-<key> <tag-of-origin/main>`.
2. In de nieuwe map: dependencies installeren, .env kopiëren, geen poort delen met de andere worktree (U1).
3. Werken, testen, committen, pushen, PR openen; de hoofdmap blijft ongemoeid.
4. Na de merge: `git worktree remove ../<repo>-<key>`, dan de lokale branch weg.
5. Controle: `git worktree list`; blijft een map zonder administratie hangen: `git worktree prune`.

## 3. Per git-werkwijze: feature, bugfix, hotfix, en wanneer het past

Notatie: [int:squash] = integratiemethode uit sectie 1. "PR" = pull/merge request. Hotfix = productie is nu geraakt.

### 3.1 Trunk-based (korte branches + PR) [S23, S31, GF 2.1]
| Soort | Stappen |
|---|---|
| Feature | 1 branch van main; 2 werken, max "a couple of days" [S23]; 3 PR + review [S23 "prioritized code review"]; 4 [int:squash]; 5 branch weg; 6 release: tag op main [GF R4] |
| Bugfix | Zelfde als feature, met test die eerst faalt (GF R5) |
| Hotfix | Variant A (release uit trunk): fix op main met test, PR, [int:squash], nieuwe tag, "roll forward" [S23]. Variant B (main bevat werk zonder Go): releasebranch van de productietag; fix eerst op main; [int:cherry-pick -x] naar de releasebranch (tweede PR); tag [S23; G15; GF R5] |
| Past bij | elk team met PR's; "CD teams do not do release branches" [S23]; DORA: korte branches, dagelijks mergen [S31] |

### 3.2 GitHub flow [S24]
| Soort | Stappen |
|---|---|
| Feature | branch van main; commits; PR; review; "merge your pull request" [S24]; branch weg; deploy volgt uit de eigen pipeline (de pagina noemt het niet) |
| Bugfix | Hetzelfde |
| Hotfix | Niet gedefinieerd [S24]. Zelfde flow met voorrang; [int:squash]. Terugdraaien: [int:revert] [S38] |
| Past bij | continue levering met één default-branch; Driessen raadt het aan boven git flow [S27, OPINION]. De pagina zegt zelf niets over teamgrootte |

### 3.3 GitLab flow [S25, S26]
| Soort | Stappen |
|---|---|
| Feature | MR naar main; [int:squash of merge]; daarna main -> production (of pre-production -> production) [int:fast-forward of merge]; "when main is ready to deploy, merged into production" [S26] |
| Bugfix | Zelfde route |
| Hotfix | Niet op de gelezen pagina's (U2). Bij langlevende releasebranches: "If undefined and unenforced, every change becomes a hotfix." [S25]: leg vast welke fix waarheen gaat |
| Past bij | meerdere onderling afhankelijke services, omgevingen met eigen goedkeuring [S26]; of meerdere ondersteunde versies [S25] |

### 3.4 Git flow [S27, S30]
| Soort | Stappen |
|---|---|
| Feature | branch van develop; werken; naar develop [int:merge --no-ff] [S27] |
| Bugfix | Niet apart gedefinieerd in S27; gebruik de feature-procedure (DESIGN) |
| Release | release-branch van develop; alleen stabiliseren, "Adding large new features here is strictly prohibited" [S27]; naar main [int:merge --no-ff] + tag; terug naar develop [int:merge] |
| Hotfix | hotfix-branch van main [S27]; fix; naar main [int:merge --no-ff] + tag; terug naar develop, of naar de release-branch als die bestaat [S27] |
| Past bij | software met versies in omloop, "explicitly versioned" [S27 2020]. Voor continue levering raadt de auteur iets eenvoudigers [S27] |

### 3.5 Releasebranches (Release Flow, Azure) [G15, S18, S23]
| Soort | Stappen |
|---|---|
| Feature | korte topic-branch van main; PR naar main [int:squash]; branch weg [S18] |
| Bugfix | zelfde |
| Release | branch release/<n> van main ("close to your release", bijvoorbeeld einde sprint) [S18]; alleen fixes; de branch wordt niet terug-gemerged [S18] |
| Hotfix | fix eerst in main (PR [int:squash]); daarna [int:cherry-pick] op een nieuwe branch van de releasebranch, PR naar de releasebranch [S18; G15] |
| Past bij | grote teams en vaste releasecadans ("over 200 pull requests a day" [GF G15]); elke actieve releasebranch is een extra versie om te ondersteunen [S18] |

### 3.6 OneFlow [S28]
| Soort | Stappen |
|---|---|
| Feature | branch van main; de integratiemethode is "immaterial" voor de flow [S28]; auteur kiest rebase; merge --no-ff geeft "only one commit" om terug te draaien [S28] |
| Bugfix | zelfde |
| Release | release-branch; tag op de tip; merge in main [S28] |
| Hotfix | branch van de laatste versietag; afronden zoals een release; bestaat al een release-branch, merge dan daarheen [S28] |
| Past bij | één permanente branch, expliciete versies; de auteur zegt dat het voor continue levering waarschijnlijk te zwaar is (GF G19) |

### 3.7 Fork-model [S19, S41, S37]
| Soort | Stappen |
|---|---|
| Feature | fork; branch in de fork; PR naar upstream; maintainers reviewen en voegen samen ([int:squash] is DESIGN, S19 noemt geen methode) |
| Bugfix | zelfde |
| Hotfix | meestal door een maintainer in upstream (AFLEIDING S19: kernbijdragers hebben commitrechten); anders PR vanuit een fork |
| Bijwerken | `git fetch upstream` + merge in de eigen default-branch [S37] |
| Past bij | "a large number of casual or infrequent committers" [S19]; voor 2-5 ontwikkelaars niet nodig [S19] |

## 4. Per werkproces: bug melden, bugfix, hotfix en git

Uitgangspunt: de procesbestanden zijn leidend. Git-aanbeveling per proces komt uit [GF 1.2] (DESIGN van het onderzoek, geen procesregel). In de procesbestanden komen de woorden worktree, rebase, cherry-pick, fast-forward, --no-ff en force-with-lease niet voor (gegrepd, 0 treffers in alle vijf) (STILTE).

### 4.1 Gemeenschappelijk [COM]
- Bug melden: bug-item met Gherkin-spec, status Backlog (spec:draft), P1; PO zegt `ready <key>` [COM H; manual bug-melden.md]. Bug tijdens het werk: "in this run or a new item?"; nieuw item met `source: <key>` wacht op de PO [COM L2].
- Hotfix: type hotfix, expedite zonder Refining en Ready, maximaal 1 [COM I2, L3]; `expedite <key>` door de incident-eigenaar [COM H]. Rollback door persoon of pipeline, nooit de agent [COM D1]; oorzaak via een nieuw gekoppeld bug-item [COM D3]; fix forward of revert [COM D4, D5]. Het item wordt niet heropend [COM D2].
- De agent pusht alleen zijn item-branch na `pr <key>` [GF R2]; een persoon voegt samen [COM L4]. Branchnaam <type>/<key>-<slug> [GF R1].

### 4.2 Koppeling per proces

| Proces | Bug melden (states) | Bugfix (states, git) | Hotfix (transitie, states, git) | Git-methode (GF 1.2) |
|---|---|---|---|---|
| Kanban [K] | Backlog -> Refining -> Ready -> Next (commit P4) [K 0.3, COM I3]; bug in werk: K r. 183 (regel 8 van 2.5) | In progress -> In review (PR; T8 terug bij wijzigingen) -> Ready to release (T9 merge, solo T33) -> Done (T10 Go) | T15: Backlog -> In progress (incident-eigenaar; max 1; mag WIP passeren; tweede alleen met `expedite <key> over <eerste>`); daarna dezelfde review/merge/Go; mislukte check: vlag "rolled back" (T12, T34) of revert (T29, T28) | TBD + squash; tag bij de Go |
| Scrum met AI [SCR] | Backlog -> Refining -> Ready -> Sprint Backlog (T8 bij sprintplanning); bug in de sprint: T8b (Ready -> Sprint Backlog, "PO informed") | In Progress -> In Review (T10) -> Done (T11: merge; Done = gemerged) -> Released (T16: Go + groene check) | T19: Backlog -> In Progress (incident-eigenaar = release approver; slaat Ready en Sprint Backlog over; één expedite-lane); T25: revert -> Removed | TBD + squash; Release Flow aangeboden bij één deploy per sprint |
| Scrumban [SB] | Backlog -> Refining -> Ready -> Design (T10, pull); bug in lopend item: T22 (Build -> Build, "in this run") | Design -> Build -> Review -> Release (T24: merge door een persoon; Release = gemerged, wacht op Go) -> Done | T30: Backlog -> Build (incident-eigenaar; max 1; mag limiet en totaalcap met 1 passeren); T40: vlag "rolled back" in Release; T29: revert -> Removed | TBD + squash |
| Agile [AG] | Backlog -> Refining -> Ready -> In progress (iteratieplan); bug tijdens de iteratie: regel 165 (b) en 241: "PO informed" | In progress -> In review (PR) -> Merged (T8 / solo T9) -> Done (T10 Go) | T20: Backlog -> In progress (incident-eigenaar; slaat Ready en iteratieplan over; max 1 hotfix; mag limiet passeren); T12: vlag; T13: revert via gekoppeld revert-chore -> Removed | TBD + squash; releasebranch alleen "just in time" |
| Autonoom [AU] | Backlog -> Refining -> Ready; alleen geschikte bugs; anders T2 / T2b: Handed over | Ready -> Building (T6) -> Verifying (T9: bot opent PR) -> Awaiting Go (T14) -> Releasing (T20) -> Done (T25) | Geen hotfix: T2 draagt over aan het teamproces van het project [AU regel 51; manual autonoom.md]. Dan geldt het hotfixpad van dat proces | GitHub flow; niets op main voor de Go (variant A of B [AU 2.6]); T26: rollback -> Removed |

### 4.3 Wat de procesbestanden niet zeggen (STILTE: kandidaten voor regels)
1. Naam en startpunt van een hotfix-branch. [GF R5] stelt hotfix/<key>-pick voor, maar staat niet in de procesbestanden.
2. Of een hotfix vanaf main, vanaf de productietag of vanaf een releasebranch start; en dat de fix eerst naar main gaat. [GF R5] en de manual-pagina hotfix.md (stap 7-8) beschrijven het; geen procesbestand regelt het.
3. De integratiemethode per stap (squash voor alles; revert-PR; cherry-pick voor de backport): alleen [GF 1.2], [COM D4b] (revert-PR) en manual git-werkwijze-kiezen.md.
4. Hoe branches bijgewerkt worden (merge of rebase) en of force-with-lease is toegestaan. [GF R2] verbiedt force-pushes door de agent; verder niets.
5. Hoe parallelle items van de agent gescheiden worden: Autonoom heeft Building tot 2 [AU T6]; Scrum met AI laat "an agent may start it" toe [SCR T9]. Geen bestand noemt een worktree per item.
6. Wat er gebeurt met de branch bij terugkeer naar Refining: "the branch and the work folder stay" [AG T14; SCR T15; AU T16]; hoe lang die mag blijven staan staat er niet; [GF R7] heeft alleen een waarschuwing na 1 werkdag.
7. Hoe een revert-PR wordt samengevoegd (squash of merge commit): [COM D4b] noemt alleen "merged with its own review".

### 4.4 Stroom per proces: hotfix in tekst
Elke hotfix gaat dezelfde logische weg: melding -> incident-eigenaar zegt expedite -> item in de eerste bouwstatus -> branch -> test voor de ene gebroken regel -> PR -> review door een ander -> merge door een persoon -> Go van de release approver -> deploy met controle -> bij rood: rollback. De statusnamen verschillen volgens de tabel in 4.2. Een tweede hotfix wacht (L3).

## 5. Voorstel: aparte sectie "Git" in de handleiding

Aanleiding: eigenaar vindt de huidige pagina (howto/git-werkwijze-kiezen.md, 60 regels) te kort; hotfix en bug melden hangen af van de werkwijze; "samenvoegen is altijd squash. Maar wanneer merge, rebase of andere actie? En worktrees?"

### 5.1 Pagina's (één vraag per pagina)
| Nr | Pagina | Vraag die de pagina beantwoordt | Diagrammen |
|---|---|---|---|
| G0 | Git in dit werkproces: overzicht | Waar komt git voor in de statussen van mijn proces? | D0 (statusbalk met git-momenten, geen git-graph) |
| G1 | Een werkwijze kiezen | Welke git-werkwijze past bij mijn team en proces? | keuzeboom (flowchart) |
| G2 | Samenvoegen: merge, squash, rebase | Hoe komt werk op main, en wat doet dat met de geschiedenis? | D1 t/m D4 |
| G3 | Wanneer welke actie | Welke actie kies ik in welke situatie? (beslistabel 1.4) | D5, D8 |
| G4 | Een branch bijwerken | Merge ik main in mijn branch of rebase ik? Wat is --force-with-lease? | D5 |
| G5 | Een fix of release terug-mergen | Hoe komt een hotfix in alle branches? | D6, D7 |
| G6 | Terugdraaien | Hoe draai ik een merge of release terug? | D8 |
| G7 | Worktrees | Hoe werk ik aan twee dingen tegelijk, ook met meerdere agents? | D16 |
| G8 | Trunk-based | Hoe loopt een feature, bug en hotfix hier? | D9 |
| G9 | GitHub flow | idem | D10 |
| G10 | GitLab flow | idem | D11 |
| G11 | Git flow | idem | D12, D13 |
| G12 | Releasebranches | idem | D14 |
| G13 | OneFlow | idem | D15 |
| G14 | Fork-model | idem | D17 |
| G15 | Bug melden, per werkproces | Welke stappen in mijn bord en welke git-stappen? | overzicht uit 4.2 |
| G16 | Hotfix, per werkproces | idem voor een hotfix; vervangt het deel in howto/hotfix.md | D6 |

Per methodepagina (G8-G14) dezelfde opbouw: één diagram, de drie tabellen uit sectie 3, "wanneer past het", "wanneer niet". Bestaande pagina's bug-melden.md en hotfix.md houden hun stappen; de git-stappen verhuizen naar G15 en G16 en de procestabel (4.2) staat daar.

### 5.2 Diagram-specificatie (voor een latere renderer)
Schema: {"id","title","branches":[namen, max 4],"commits":[{"id","branch","label"}],"merges":[{"from","into","method":"squash|merge|rebase|ff","label"}],"picks":[{"from_commit","into_branch","label"}],"tags":[{"commit","label"}],"reverts":[{"commit","label"}]}. Volgorde van "commits" is de tijdsvolgorde. Een merge telt als commit. Labels maximaal 4 woorden; maximaal ~10 commits. Branchnamen met "-" (mermaid-gitGraph kent geen "/" [GF G43]).

```json
{"id":"D1","title":"Squash merge","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"feat","label":"wip 1"},{"id":"c","branch":"feat","label":"wip 2"},{"id":"d","branch":"feat","label":"fix test"}],"merges":[{"from":"feat","into":"main","method":"squash","label":"item in 1 commit"}]}
{"id":"D2","title":"Merge commit","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"feat","label":"stap 1"},{"id":"c","branch":"feat","label":"stap 2"},{"id":"m","branch":"main","label":"main werkt door"}],"merges":[{"from":"feat","into":"main","method":"merge","label":"merge commit"}]}
{"id":"D3","title":"Rebase and merge","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"feat","label":"stap 1"},{"id":"c","branch":"feat","label":"stap 2"}],"merges":[{"from":"feat","into":"main","method":"rebase","label":"nieuwe SHA's, lineair"}]}
{"id":"D4","title":"Fast-forward","branches":["production","main"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"main","label":"item K1"},{"id":"c","branch":"main","label":"item K2"}],"merges":[{"from":"main","into":"production","method":"ff","label":"wijzer schuift op"}]}
{"id":"D5","title":"Branch bijwerken: merge of rebase","panels":[{"name":"merge main erin","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"feat","label":"stap 1"},{"id":"c","branch":"main","label":"nieuw op main"},{"id":"d","branch":"feat","label":"main erin"}],"merges":[{"from":"main","into":"feat","method":"merge","label":"merge commit"}]},{"name":"rebase op main","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"c","branch":"main","label":"nieuw op main"},{"id":"b2","branch":"feat","label":"stap 1 (nieuw)"}],"note":"push met --force-with-lease"}]}
{"id":"D6","title":"Hotfix naar releasebranch","branches":["main","hotfix","release"],"commits":[{"id":"a","branch":"main","label":"v1.4"},{"id":"r","branch":"release","label":"van tag v1.4"},{"id":"f","branch":"hotfix","label":"fix + test"},{"id":"m","branch":"main","label":"fix op main"},{"id":"p","branch":"release","label":"fix (pick)"}],"merges":[{"from":"hotfix","into":"main","method":"squash","label":"PR 1"}],"picks":[{"from_commit":"m","into_branch":"release","label":"cherry-pick -x"}],"tags":[{"commit":"p","label":"v1.4.1"}]}
{"id":"D7","title":"Git flow: hotfix terug","branches":["main","develop","hotfix"],"commits":[{"id":"a","branch":"main","label":"1.1"},{"id":"d","branch":"develop","label":"werk door"},{"id":"h","branch":"hotfix","label":"fix"},{"id":"m1","branch":"main","label":"hotfix naar main"},{"id":"m2","branch":"develop","label":"hotfix terug"}],"merges":[{"from":"hotfix","into":"main","method":"merge","label":"--no-ff"},{"from":"hotfix","into":"develop","method":"merge","label":"--no-ff"}],"tags":[{"commit":"m1","label":"1.1.1"}]}
{"id":"D8","title":"Revert","branches":["main","feat"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"b","branch":"feat","label":"item"},{"id":"m","branch":"main","label":"item gemerged"},{"id":"r","branch":"main","label":"revert van item"}],"merges":[{"from":"feat","into":"main","method":"squash","label":"item"}],"reverts":[{"commit":"m","label":"nieuwe commit"}]}
{"id":"D9","title":"Trunk-based: feature, bug, hotfix","branches":["main","feat-K12","fix-K20"],"commits":[{"id":"a","branch":"main","label":"v1.4"},{"id":"b","branch":"feat-K12","label":"K12"},{"id":"c","branch":"fix-K20","label":"K20 test + fix"},{"id":"m1","branch":"main","label":"K12"},{"id":"m2","branch":"main","label":"K20"}],"merges":[{"from":"feat-K12","into":"main","method":"squash","label":"PR"},{"from":"fix-K20","into":"main","method":"squash","label":"PR"}],"tags":[{"commit":"m2","label":"v1.5"}]}
{"id":"D10","title":"GitHub flow","branches":["main","feat-A3"],"commits":[{"id":"a","branch":"main","label":"v7"},{"id":"b","branch":"feat-A3","label":"A3 stap 1"},{"id":"c","branch":"feat-A3","label":"A3 stap 2"},{"id":"m","branch":"main","label":"A3"}],"merges":[{"from":"feat-A3","into":"main","method":"squash","label":"PR na review"}],"tags":[{"commit":"m","label":"v8"}]}
{"id":"D11","title":"GitLab flow: production","branches":["main","feat-G7","production"],"commits":[{"id":"a","branch":"main","label":"start"},{"id":"p0","branch":"production","label":"start"},{"id":"b","branch":"feat-G7","label":"G7"},{"id":"m","branch":"main","label":"G7"}],"merges":[{"from":"feat-G7","into":"main","method":"squash","label":"MR"},{"from":"main","into":"production","method":"ff","label":"release = Go"}]}
{"id":"D12","title":"Git flow: feature en release","branches":["main","develop","feature-S5","release-1.1"],"commits":[{"id":"a","branch":"main","label":"1.0"},{"id":"b","branch":"feature-S5","label":"S5"},{"id":"c","branch":"develop","label":"S5 erin"},{"id":"r","branch":"release-1.1","label":"versie 1.1"},{"id":"m","branch":"main","label":"release 1.1"},{"id":"d","branch":"develop","label":"release terug"}],"merges":[{"from":"feature-S5","into":"develop","method":"merge","label":"--no-ff"},{"from":"release-1.1","into":"main","method":"merge","label":"--no-ff"},{"from":"release-1.1","into":"develop","method":"merge","label":"terug"}],"tags":[{"commit":"m","label":"1.1"}]}
{"id":"D14","title":"Releasebranch (Release Flow)","branches":["main","topic-H2","releases-M130"],"commits":[{"id":"a","branch":"main","label":"sprint 130"},{"id":"r","branch":"releases-M130","label":"gesneden"},{"id":"b","branch":"topic-H2","label":"H2 fix"},{"id":"m","branch":"main","label":"H2"},{"id":"p","branch":"releases-M130","label":"H2 (pick)"}],"merges":[{"from":"topic-H2","into":"main","method":"squash","label":"PR 1"}],"picks":[{"from_commit":"m","into_branch":"releases-M130","label":"cherry-pick, PR 2"}]}
{"id":"D15","title":"OneFlow","branches":["main","feature-L4","release-2.4.0","hotfix-2.4.1"],"commits":[{"id":"a","branch":"main","label":"2.3.0"},{"id":"b","branch":"feature-L4","label":"L4"},{"id":"c","branch":"main","label":"L4"},{"id":"r","branch":"release-2.4.0","label":"2.4.0"},{"id":"h","branch":"hotfix-2.4.1","label":"fix 2.4.1"}],"merges":[{"from":"feature-L4","into":"main","method":"merge","label":"--no-ff"},{"from":"release-2.4.0","into":"main","method":"merge","label":"vastleggen"},{"from":"hotfix-2.4.1","into":"main","method":"merge","label":"--no-ff"}],"tags":[{"commit":"r","label":"2.4.0"},{"commit":"h","label":"2.4.1"}]}
{"id":"D17","title":"Fork-model","branches":["upstream-main","fork-main","fork-feat"],"commits":[{"id":"a","branch":"upstream-main","label":"start"},{"id":"b","branch":"fork-main","label":"kopie"},{"id":"c","branch":"fork-feat","label":"bijdrage"},{"id":"m","branch":"upstream-main","label":"bijdrage"}],"merges":[{"from":"fork-feat","into":"upstream-main","method":"squash","label":"PR over forks"}]}
{"id":"D16","type":"worktrees","title":"Worktrees: één repo, drie mappen","repo":"repo/.git (gedeeld)","worktrees":[{"path":"repo","branch":"feat-K12"},{"path":"repo-hotfix-K20","branch":"hotfix-K20"},{"path":"repo/.claude/worktrees/pr-1234","branch":"PR 1234 (review)"}],"note":"elke branch in maar één map"}
```
D0 en de keuzeboom van G1 zijn flowcharts, geen git-graph; de inhoud staat in sectie 4.2 en in GF 1.2. D13 is vrijgelaten (D12 en D7 dekken git flow).

### 5.3 Wat bij de eigenaar blijft
Zie sectie 6.

## 6. Open beslissingen voor de eigenaar
- O1 Samenvoegen: squash als standaard voor één item (rij 1 van de tabel), met uitzonderingen (rij 3, 4, 5, 10, 11)? Of expliciet "altijd squash behalve release-/terug-merges"? GF vroeg dit al als O1.
- O2 Branch bijwerken: regel "eigen niet-gepushte branch rebasen; zodra de PR open staat main in de branch mergen"? Of alleen merge (eenvoudiger voor agents)? Of rebase verplicht?
- O3 Force-push: --force-with-lease toestaan voor mensen op hun eigen item-branch? GF R2 verbiedt het voor de agent.
- O4 Hotfix-startpunt: altijd main met roll forward; of releasebranch van de productietag als main werk zonder Go bevat (GF R5)? Hoe heet de branch?
- O5 Releasebranch terug-mergen: nee (cherry-pick, Azure/trunk) of ja (git flow/OneFlow)? Hangt af van de gekozen methode.
- O6 Worktrees: verplicht per agent of per parallel item? Standaardlocatie .claude/worktrees/ in .gitignore; .worktreeinclude voor .env; wie ruimt op (sweep of persoon)? Poorten en databases: eigen regel nodig (U1).
- O7 Ondertekende commits vereist? Dat sluit rebase-and-merge uit op GitHub [S9, S11].
- O8 Merge queue: GF zegt nee voor autonoom; voor team-processen open.
- O9 Fork-model opnemen als werkwijze of alleen noemen? De vijf processen gaan uit van één repository met item-branches (GF R1).
- O10 Procesbestanden aanvullen met de STILTE-punten uit 4.3 (branchnaam hotfix, integratiemethode per stap, parallelle items)? Of alleen in de nieuwe sectie "Git"?
- O11 Renderer: eigen JSON-spec (5.2) of mermaid gitGraph (GF gebruikt mermaid; D5 en D16 zijn daar niet in te tekenen)?
- O12 Aparte sectie "Git" met 17 pagina's of minder? Voorstel kleinste versie: G0-G7, G15, G16 plus één pagina met de zeven methoden.

## 7. UNVERIFIED (geen bron; geen regel hierboven hangt hiervan af, tenzij als DESIGN of AFLEIDING gemarkeerd)
- U1 Poorten, databases en caches die twee worktrees delen: geen bron gevonden. S34/S7 noemen alleen untracked bestanden en dependencies.
- U2 GitLab flow hotfix ("upstream first"): niet op de gelezen pagina's [S25, S26; GF U1].
- U3 Of een merge commit die via het GitHub-web wordt gemaakt als ondertekend en geverifieerd telt: S12 zegt dit alleen voor de squash-commit ("GitHub would sign the final squash commit"), niet voor de merge commit.
- U4 Hoe bisect zich precies gedraagt na squash (gedrag is afgeleid uit S6 + S16; geen bron zegt het).
- U5 Dat release notes uit git log "één regel per item" geven bij squash: afgeleid uit S16; S39 noemt alleen PR's.
- U6 "Elke commit is groen" als voorwaarde voor rebase-and-merge: afgeleid uit S6 (non-buildable commits); geen bron stelt de regel.
- U7 Dat een hotfix in het fork-model door een maintainer in upstream gebeurt: afgeleid uit S19.
- U8 Dat Azure DevOps en GitLab squash-commits ondertekenen: niet onderzocht.
- U9 GitHub-instelling "Require linear history" blokkeert ook de merge-commit-knop; S12 zegt "prevents collaborators from pushing merge commits"; het gedrag van de merge-knop is niet apart gelezen.
- U10 Twee agents met gestapelde of overlappende PR's: S36 noemt alleen same-file edits voor agent teams; een regel voor gewone PR's is AFLEIDING.
- U11 DORA-bewijs dat squash of merge de prestaties verandert: niet gevonden. S31 en S32 gaan over branchduur en batchgrootte, niet over de merge-methode.
