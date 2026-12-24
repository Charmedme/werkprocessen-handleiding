---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een project inrichten
---

# Een project inrichten

> **In het kort**
>
> * Wie: de persoon die het project inricht, vaak de [Tech Lead](../rollen/tech-lead.md) of [DevOps Engineer](../rollen/devops-engineer.md).
> * Wanneer: één keer per project, en bij een wissel van werkproces.
> * Wat je nodig hebt: [Claude Code](../naslag/begrippen.md#claude-code) in de repository, met de [plugin](../naslag/begrippen.md#plugin) dev-setup. Voor de harde checks op de server: beheerrechten.
> * Resultaat: het [werkproces](../naslag/begrippen.md#werkproces), de [git-werkwijze](../naslag/begrippen.md#git-werkwijze) en de checks staan vast in het project.

Voordat je team met [agents](../naslag/begrippen.md#ai-agent) werkt, leg je één keer vast hoe jullie werken. Dan weet elke agent welk werkproces geldt, wie beslist en welke checks een stap tegenhouden. Op deze pagina richt je het project in, stap voor stap.

Je richt een project in met de [wizard](../naslag/begrippen.md#wizard) `/setup` in Claude Code. Claude Code is het programma waarin je met de agent werkt. Het commando `/setup` komt uit de plugin dev-setup: een uitbreiding van Claude Code. Hoe je die installeert, lees je in [Wat je nodig hebt](../06-eerste-item.md#wat-je-nodig-hebt). De schermen voor het werkproces en de harde checks komen uit de plugin work-process. Die plugin is gepland en staat nog niet in de marketplace.

De wizard legt het werkproces per repository vast: één repository volgt één werkproces. Lees [Twee afspraken voor elke repository](../git/overzicht.md#twee-afspraken-voor-elke-repository).

![De wizard in acht schermen. Op zes zeshoeken kies jij.](../img/setup-stappen.svg "De wizard in acht schermen. Op elk keuzescherm neemt ok de aanbevolen antwoorden over.")

Het diagram toont de acht schermen van boven naar beneden. De wizard vindt eerst de feiten. Daarna kies jij op zes schermen. Na jouw goedkeuring schrijft de wizard de bestanden en controleert hij elke check.

Voordat je begint, zie je eerst wat de wizard voor je klaarzet en welke keuzes je maakt. Dan herken je ze straks in de schermen.

## Wat de wizard voor je schrijft en instelt

| Bestand | Inhoud |
|---|---|
| `.claude/process.json` | Het proces, de mensen, de kolommen, de limieten en de checks |
| `.claude/rules/delivery.md` | De secties "Way of working", "Release", "Process" en "Hard checks" |
| `.claude/settings.json` | De regels voor wat een agent niet mag of eerst moet vragen, en de [hooks](../naslag/begrippen.md#hook). Een hook is een script dat Claude Code op een vast moment draait. |
| `.claude/hooks/` en `.dev-flow/` | De scripts van de checks |
| CI-bestand, `CODEOWNERS`, `.gitignore` | De verplichte checks en de [code-eigenaren](../naslag/begrippen.md#code-eigenaar) van [bewaakte bestanden](../naslag/begrippen.md#bewaakt-bestand). Een bewaakt bestand mag een agent alleen met toestemming aanpassen. |

Een [releasebranch](../naslag/begrippen.md#releasebranch) kan dezelfde serverregels krijgen als main. Lees [Twee afspraken voor elke repository](../git/overzicht.md#twee-afspraken-voor-elke-repository). De route van een fix naar een releasebranch staat in [Bug en hotfix per werkproces](../git/bug-en-hotfix.md).

`CLAUDE.md` is het bestand met de vaste instructies voor de agent. De wizard schrijft nooit in een bestaand `CLAUDE.md`, en nooit in je eigen instellingen in je thuismap. Hij toont de regels, en jij voegt ze toe.

## De keuzes voor de harde checks in gewone woorden

In stap 11 kies je de harde checks per groep. De tabel zegt in gewone woorden wat elke groep doet.

| Groep | Wat de checks doen |
|---|---|
| Fouten van agents | De agent mag geen [vergrendelde test](../naslag/begrippen.md#vergrendelde-test) aanpassen, geen gevaarlijk commando uitvoeren en geen geheim lezen. Elke commit krijgt een [lint-check](../naslag/begrippen.md#lint-check): een controle op vaste regels voor vorm en stijl. |
| Beslismomenten van mensen | De agent vraagt toestemming voor een wijziging van een bewaakt bestand, voor uitrollen en voor een post in de [tracker](../naslag/begrippen.md#tracker). |
| Verplaatsen op het bord | De agent controleert de [kolomlimieten](../naslag/begrippen.md#kolomlimiet), de [ready-check](../naslag/begrippen.md#ready-check) bij het [oppakken](../naslag/begrippen.md#oppakken) en het bewijs voor [Done](../naslag/begrippen.md#done). |
| Server en CI | De git-server weigert een push naar main. Hij weigert ook een merge zonder review van een ander of met een rode check. Voor een uitrol naar een omgeving, zoals productie, eist de server de goedkeuring van een mens. |
| Veilig draaien | De agent draait de tests aan het einde van een beurt: als hij klaar is met een antwoord. Werkt de agent zonder toezicht, dan gelden grenzen aan tijd en budget. |
| Alleen autonoom | De agent draait de [intake](../naslag/begrippen.md#intake)-check. Een [noodstop](../naslag/begrippen.md#noodstop) zet alles uit, en een code-eigenaar keurt de intake goed. |

## De stappen in drie regels

Nu je weet wat je krijgt, ga je aan de slag. Eerst de stappen in het kort.

1. Start de wizard en bevestig de feiten.
2. Kies rol, werkproces, werkwijze, checks en vangrails (regels voor agents).
3. Keur de lijst goed en laat de wizard schrijven en controleren.

## Stap voor stap

1. Typ `/setup` in Claude Code. Zie je geen wizard? Installeer dan eerst de plugin dev-setup: lees [Wat je nodig hebt](../06-eerste-item.md#wat-je-nodig-hebt).

   Wat je ziet: de feiten die de wizard vond, met de bron. Bijvoorbeeld de git-server, je rechten, de tracker en het aantal auteurs in git.
2. Optioneel: typ `express` voor de korte weg.

   Wat je ziet: één scherm met alle aanbevolen keuzes. De wizard vraagt toch de namen per rol en de goedkeuring van de lijst.
3. Kies welke [rollen](../naslag/begrippen.md#rollen) jij zelf speelt. Werk je alleen, dan speel je alle rollen: typ dan `ok` voor "all".
4. Kies het werkproces. Lees eventueel eerst [Een werkproces kiezen](../05-kies-je-werkproces.md).
5. Noem de persoon voor elke rol.
6. Noem een vervanger voor de [Product Owner](../naslag/begrippen.md#product-owner), de [reviewer](../naslag/begrippen.md#reviewer), de [Release Manager](../naslag/begrippen.md#release-manager) en de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). De incident-eigenaar beslist bij een incident in productie.
7. Kies het ritme: hoe vaak de vaste momenten van je werkproces zijn, bijvoorbeeld de lengte van een sprint. Geef ook de namen van de kolommen in je tracker. Lees [Statussen per werkproces en tracker](../naslag/statussen.md).
8. Kies de verwachte [doorlooptijd](../naslag/begrippen.md#doorlooptijd): de tijd van start tot klaar. Heb je minder dan 20 klare items, geef dan een schatting. De wizard noemt die "best guess". Lees [Metrieken](../naslag/metrieken.md).
9. Kies de werkwijze van `/flow`: de stappen per soort werk en de twee vragenrondes. De eerste ronde zijn de vragen over het doel, bij het verzoek. De tweede ronde zijn de open vragen daarna, alleen als er iets open is. Lees [Het backlog-deel](../02-de-backlog.md).
10. Kies of de agent eerst vraagt voordat hij iets in de tracker post.
11. Kies de [harde checks](../naslag/begrippen.md#harde-check) per groep: `on`, `warn` of `off`. Met `on` houdt de check de stap tegen. Met `warn` meldt de check alleen. Met `off` staat de check uit. Lees [Harde checks aanzetten](harde-checks-aanzetten.md).
12. Kies de [vangrails](../naslag/begrippen.md#vangrails) voor agents: wat een agent nooit mag en wat altijd om toestemming vraagt.
13. Lees de lijst met bestanden en serverinstellingen, en typ `ok`.
14. Voer elke [serverinstelling](../naslag/begrippen.md#serverinstelling) uit met `apply <n>`. Heb je geen beheerrechten, geef de instelling dan aan iemand die ze wel heeft.
15. Typ `verify` als de wizard daarom vraagt.

    Wat je ziet: per check VERIFIED LIVE, SCRIPT TESTED of NOT VERIFIED. VERIFIED LIVE betekent: Claude Code of de server weigerde in deze [sessie](../naslag/begrippen.md#sessie) een echte poging. Of de wizard las de instelling terug. SCRIPT TESTED betekent: alleen het script draaide, op testinvoer. NOT VERIFIED betekent: er is geen bewijs.

## Controleren of het werkt

1. Lees het verslag van stap 15. Elke check die je hard wilde, moet VERIFIED LIVE zijn.
2. Start een nieuwe sessie. Je ziet het [bordoverzicht](../naslag/begrippen.md#bordoverzicht) aan het begin.

Als een check NOT VERIFIED is, lees dan de reden. Vaak mist een beheerrecht of een functie van je abonnement.

## Terugdraaien

Typ `undo` in de wizard. De wizard weet welke bestanden hij schreef en zet ze terug. Een serverinstelling draai je terug zoals de wizard bij die instelling toonde.
