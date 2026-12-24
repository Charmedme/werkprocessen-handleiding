---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Met worktrees parallel werken
---

# Met worktrees parallel werken

> **In het kort**
>
> * Wie: de [developer](../naslag/begrippen.md#developer), en elke [agent](../naslag/begrippen.md#ai-agent) die aan een [item](../naslag/begrippen.md#item) werkt.
> * Wanneer: je werkt aan twee items tegelijk, of meer agents werken tegelijk in één repository.
> * Regel: elke agent en elk item dat tegelijk loopt, krijgt een eigen worktree. Wie hem maakt, ruimt hem op na de merge.
> * Wat je nodig hebt: een kloon van de repository, en per worktree een vrije poort en een eigen testdatabase.
> * Resultaat: elk item heeft een eigen map, en de items zitten elkaar niet in de weg.

Werk je aan twee items tegelijk, of werken meer agents in één repository? Dan zitten jullie elkaar snel in de weg. Een worktree lost dat op. Op deze pagina lees je hoe.

Een worktree is een extra map van dezelfde repository, met een eigen [branch](../naslag/begrippen.md#branch). Zo heb je meer branches tegelijk uitgecheckt. De mappen delen de geschiedenis, de branches en de tags. Elke map heeft een eigen stand van de bestanden.

## De regels in deze werkprocessen

Eerst de afspraken. Daarna volgen de commando's en de stappen.

- Elke agent krijgt een eigen worktree. Elk item dat tegelijk met een ander item loopt, ook.
- Elke worktree heeft een eigen poort en een eigen testdatabase.
- De persoon of de agent die de worktree maakte, verwijdert hem na de merge.
- Gaat een item terug, bijvoorbeeld naar [Refining](../naslag/begrippen.md#refining), de kolom waar de agent het item verfijnt, dan blijft de branch staan. De worktree mag weg.

De regel over poorten en testdatabases is een afspraak van deze werkprocessen. Git zelf zegt daar niets over.

In het [autonome proces](../werkprocessen/autonoom.md) draait elke [run](../naslag/begrippen.md#run) in een eigen [CI-job](../naslag/begrippen.md#ci-job) op een runner, met een eigen checkout. Een runner is de machine die de CI-job uitvoert. Delen twee runs één machine, dan krijgt elke run een eigen worktree, met een eigen poort en testdatabase.

## De commando's die je nodig hebt

| Commando | Wat het doet |
|---|---|
| `git worktree add -b <branch> <map> <start>` | Maakt een nieuwe map met een nieuwe branch, vanaf het startpunt |
| `git worktree list` | Toont elke map met de commit en de branch |
| `git worktree remove <map>` | Verwijdert een schone map |
| `git worktree prune` | Ruimt de administratie op van mappen die al weg zijn |
| `git worktree lock <map>` | Beschermt een map tegen opruimen en verplaatsen |

## Een item in een eigen worktree bouwen

1. Haal de laatste stand op: `git fetch origin`.
2. Maak de worktree met de branch van het item: `git worktree add -b fix/SHOP-20-btw-korting ../shop-SHOP-20 origin/main`.
3. Ga naar de nieuwe map. Installeer de dependencies en zet de bestanden die git niet volgt klaar, zoals `.env`.
4. Geef de app in deze map een eigen poort en een eigen testdatabase.
5. Werk, test, commit en push zoals altijd. De andere map blijft zoals hij was.
6. Verwijder de worktree na de merge: `git worktree remove ../shop-SHOP-20`. Verwijder daarna de lokale branch.
7. Controleer met `git worktree list`. Staat er nog een map die al weg is? Ruim op met `git worktree prune`.

Gebruik dezelfde stappen voor een [hotfix](../naslag/begrippen.md#hotfix) terwijl je aan een [feature](../naslag/begrippen.md#feature) werkt. Start dan vanaf main of vanaf de [tag](../naslag/begrippen.md#tag) van de versie in productie. Je hoeft je werk niet eerst weg te zetten.

## Wat een worktree niet kan

Een worktree werkt goed, maar hij heeft grenzen. Houd daar rekening mee.

- Een branch kan maar in één worktree tegelijk uitgecheckt zijn. `git worktree add` weigert een branch die al ergens anders open staat.
- Een worktree is een nieuwe checkout. Bestanden die git niet volgt, zoals `.env`, ontbreken. Installeer de dependencies in elke worktree opnieuw.
- `git worktree remove` verwijdert alleen een schone map: zonder wijzigingen en zonder nieuwe bestanden. Met `--force` kan het toch.
- Wis je een map met de hand, dan blijft de administratie staan. Ruim die op met `git worktree prune`.
- Werk je met submodules? Git ondersteunt die in worktrees nog niet volledig.
- Een nieuwe branch of tag zie je meteen in elke worktree. De mappen delen die.

## Worktrees in Claude Code

[Claude Code](../naslag/begrippen.md#claude-code) kan zelf worktrees maken. Dat werkt net anders dan `git worktree add`.

- `claude --worktree <naam>` maakt de map `.claude/worktrees/<naam>/`. Standaard heet de nieuwe branch `worktree-<naam>`. Een naam als `fix/SHOP-20-filter` krijg je zo niet.
- Daarom gebruiken deze werkprocessen `git worktree add`: dan krijgt de branch de naam van het item.
- Zet `.claude/worktrees/` in `.gitignore` als je toch `--worktree` gebruikt.
- Een bestand `.worktreeinclude` in de hoofdmap van de repository kopieert bestanden die git negeert, zoals `.env`, naar de nieuwe worktree.
- Sluit je een interactieve [sessie](../naslag/begrippen.md#sessie) af en staat er werk in de worktree? Dan vraagt Claude Code: houden of verwijderen. Bestanden die git negeert, kun je daarbij kwijtraken.
- Een [sub-agent](../naslag/begrippen.md#sub-agent) met de instelling `isolation: worktree` in het bestand van de sub-agent krijgt een eigen worktree. Zonder wijzigingen kan Claude Code die direct opruimen.
- Een worktree die je met `git worktree add` buiten `.claude/worktrees/` maakt, ruimt Claude Code niet op. Dat doe jij.

Werken agents aan dezelfde bestanden, of hangt het werk sterk van elkaar af? Laat dan één sessie het werk doen, eventueel met een sub-agent. Een team van agents past daar minder goed. Zo'n team is een groep agents die elk een eigen sessie hebben en samenwerken.

## Terugdraaien

- Typ `git worktree remove <map>` om een worktree weg te halen. De branch blijft bestaan.
- Staan er nog wijzigingen in de map, dan weigert git dat. Met `git worktree remove --force <map>` gaat de map toch weg.

> **Let op**
>
> Met `--force` ben je de wijzigingen in die map kwijt. Zet ze eerst in een commit als je ze wilt houden.

## Controleren of het werkt

- `git worktree list` toont één map per lopend item, en geen map van een item dat al gemerged is.
- Twee apps in twee worktrees draaien tegelijk zonder fout over een poort.

Bronnen:

- [git-scm.com, git worktree](https://git-scm.com/docs/git-worktree)
- [Claude Code Docs, Worktrees](https://code.claude.com/docs/en/worktrees.md)
- [Claude Code Docs, Subagents](https://code.claude.com/docs/en/sub-agents.md)
- [Claude Code Docs, Agent teams](https://code.claude.com/docs/en/agent-teams.md)
- Ontwerp van de werkprocessen: het besluit van de eigenaar van de werkprocessen over worktrees, en de git-regels per werkproces.

## Lees verder

- [Een branch bijwerken](branch-bijwerken.md)
- [Git in de werkprocessen](overzicht.md)
