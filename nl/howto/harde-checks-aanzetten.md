---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Harde checks aanzetten
---

# Harde checks aanzetten

> **In het kort**
>
> * Wie: de persoon die het project inricht, met beheerrechten voor de server.
> * Wanneer: in de [wizard](../naslag/begrippen.md#wizard) `/setup`, op het scherm van de harde checks.
> * Wat je nodig hebt: beheerrechten op de git-server. Soms een betaald abonnement van de server of de tracker.
> * Resultaat: de checks die een stap echt tegenhouden, met bewijs dat ze werken.

Een check helpt alleen als hij echt werkt. Op deze pagina zet je de harde checks aan, en laat je de wizard bewijzen dat ze werken. Zo weet je welke stappen echt tegengehouden worden.

Een **harde check** houdt een stap tegen. Een **zachte check** meldt het probleem, maar iemand kan eromheen. Een check is pas hard als de wizard het bewijs vond.

Je ziet eerst welke checks het belangrijkst zijn en wat je abonnement moet kunnen. Daarna volgen de stappen.

## De belangrijkste harde checks

Eerst een paar woorden uit de tabel. Branchbeveiliging is een regel op de git-server die een branch beschermt, bijvoorbeeld main. Een omgeving is een plek waar je software draait, zoals productie. Bij een omgeving kan de server een verplichte reviewer eisen: een mens die elke uitrol goedkeurt. De Go is het besluit van de [Release Manager](../naslag/begrippen.md#release-manager) dat een wijziging live mag. Go is hier geen programmeertaal.

| Check | Wat het tegenhoudt | Hard als |
|---|---|---|
| Review door een ander | Samenvoegen zonder goedkeuring van een ander | De server heeft branchbeveiliging. Een test-pull request bewijst het. |
| Goedkeuring van een omgeving | Uitrollen naar productie zonder Go | De server toont een verplichte reviewer bij de omgeving |
| Geen push naar main | Pushen naar main, ook met force | De server heeft de regel voor main |
| Verplichte checks in [CI](../naslag/begrippen.md#ci) | Samenvoegen met een rode check | De server heeft de check als verplicht ingesteld |
| [Vergrendelde tests](../naslag/begrippen.md#vergrendelde-test) | Aanpassen van een test van een regel door een agent | [Claude Code](../naslag/begrippen.md#claude-code) weigert het altijd. Op de server is de check alleen hard met een [code-eigenaar](../naslag/begrippen.md#code-eigenaar): die moet de wijziging dan goedkeuren. |
| [Bewaakte bestanden](../naslag/begrippen.md#bewaakt-bestand) | Aanpassen van instellingen of workflows door een agent | Claude Code vraagt altijd om toestemming. |

Ook een [releasebranch](../naslag/begrippen.md#releasebranch) kan dezelfde serverregels krijgen als main: lees [Twee afspraken voor elke repository](../git/overzicht.md#twee-afspraken-voor-elke-repository).

Veel van deze checks draaien op de server. Of dat kan, hangt af van je abonnement.

## Wat je abonnement moet kunnen

Of de server een regel kan afdwingen, hangt af van je abonnement. De wizard leest dat bij elke check na op de server. Hij gaat er nooit van uit.

- **GitHub, ruleset**: alleen met GitHub Team of Enterprise. Een ruleset is een set regels voor branches op GitHub, een nieuwere vorm van [branchbeveiliging](../naslag/begrippen.md#branchbeveiliging).
- **GitHub, gewone branchbeveiliging**: in een openbare repository ook met Free. In een privé-repository met Pro of Team.
- **GitLab, verplichte goedkeuring**: alleen met Premium of hoger.
- **Geen van deze**: de check blijft zacht. De wizard meldt dat in het verslag.

Bron: de documentatie van GitHub over rulesets, abonnementen en beschermde branches. Ook de documentatie van GitLab over beschermde branches. Gelezen op 20 december 2026.

## De stappen in drie regels

Nu je weet welke checks er zijn, zet je ze aan. Eerst de stappen in het kort.

1. Kies per groep `on`, `warn` of `off`. Met `on` houdt de check de stap tegen, met `warn` meldt hij alleen, met `off` staat hij uit.
2. Laat iemand met beheerrechten de serverinstellingen uitvoeren.
3. Laat de wizard elke check bewijzen.

## Stap voor stap

1. Ga in de wizard naar het scherm met de harde checks. Je ziet zes groepen. Per groep zie je wat je ziet als de check blokkeert.
2. Typ per groep `on`, `warn` of `off`. Of typ `ok` voor de standaard van je proces.
3. Optioneel: typ `details` om losse checks te zien en te kiezen.
4. Lees op het scherm met de lijst de [serverinstellingen](../naslag/begrippen.md#serverinstelling). Bij elke instelling staat ook hoe je die terugdraait.
5. Voer een serverinstelling uit met `apply <n>`. Heb je geen beheerrechten, geef de instelling dan aan iemand die ze wel heeft.
6. Typ `verify`. De wizard leest de instellingen terug van de server.

## Controleren of het werkt

1. Lees het verslag van de wizard. Elke check die je hard wilde, moet VERIFIED LIVE zijn. Dat betekent: Claude Code of de server weigerde een echte poging. Of de wizard las de instelling terug van de server.
2. Optioneel: laat de wizard een test-pull request maken. Die bewijst dat de server een goedkeuring van de maker weigert.

Als een check NOT VERIFIED is, is er geen bewijs. Dan blijft hij zacht. De reden staat in het verslag. Vaak mist een beheerrecht, of je abonnement heeft de functie niet.

> **Let op**
>
> In de webpagina van de tracker kan iemand een kaart meestal toch verschuiven. Een check in de tracker houdt dat niet tegen. Daarom zit het bewijs van een mens op de git-server: de review en de goedkeuring van de omgeving.

## Terugdraaien

Typ `undo` in de wizard voor de bestanden. Een serverinstelling draai je terug zoals de wizard bij die instelling toonde.

Alle checks met hun moment en standaard staan in [Harde checks per werkproces](../naslag/harde-checks.md).
