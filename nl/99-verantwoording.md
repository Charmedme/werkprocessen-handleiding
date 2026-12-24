---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Verantwoording
---

# Verantwoording van deze handleiding

> **In het kort**
>
> * De inhoud komt uit de ontwerpbestanden van de [werkprocessen](naslag/begrippen.md#werkproces). De handleiding voegt geen nieuwe regels toe.
> * Het ontwerp is getest met scenario's per proces, niet met echte teams.
> * Delen van de [plugins](naslag/begrippen.md#plugin) zijn gepland. De handleiding noemt die "(gepland)".

Op deze pagina lees je waar de inhoud van deze handleiding vandaan komt en hoe die is gecontroleerd. Je leest ook wat de handleiding nog niet kan zeggen. Zo weet je hoe zeker de inhoud is.

## Waar de inhoud vandaan komt

De inhoud komt uit het ontwerp van de werkprocessen, versie 20 december 2026. Dat ontwerp bestaat uit deze delen:

| Onderwerp | Deel van het ontwerp |
|---|---|
| Het [backlog-deel](naslag/begrippen.md#backlog-deel) | Het gedeelde backlogproces |
| De [overdracht](naslag/begrippen.md#overdracht) | De ene overdracht "Ready for development" |
| De rollen | De rollencatalogus (de lijst van alle rollen), en het onderzoek naar rollen per werkproces van 20 december 2026 |
| De gedeelde regels | De gemeenschappelijke kern van de vijf processen |
| De vijf processen | Eén procesbeschrijving per proces, met een procesbestand dat een script kan lezen |
| De [wizard](naslag/begrippen.md#wizard) | Het ontwerp van de wizard `/setup` |
| De [git-werkwijzen](naslag/begrippen.md#git-werkwijze) | Het overzicht van git-werkwijzen per proces, en het git-onderzoek van 20 december 2026 met bronnen |
| Open vragen | De lijst met open vragen aan de eigenaar |

Soms zeggen de delen iets anders. Dan gaan het backlogproces, de overdracht en de rollencatalogus voor. De vergelijking van de processen is ouder dan het moment waarop de overdracht in elk proces gelijk werd. Daarom volgt de handleiding de [kolommen](naslag/begrippen.md#kolom) in de procesbestanden.

## Hoe het ontwerp is getoetst

De inhoud volgt het ontwerp. Het ontwerp is op drie manieren getoetst:

- Elk proces heeft bronnen met datum en citaat. Voorbeelden zijn de Scrum Guide 2020, de Kanban Guide, [DORA](naslag/begrippen.md#dora) en de documentatie van de [trackers](naslag/begrippen.md#tracker).
- Elk proces heeft een testverslag met scenario's, bijvoorbeeld een [story](naslag/begrippen.md#story) van idee tot productie en een [rollback](naslag/begrippen.md#rollback).
- Een script controleert dat de vijf procesbestanden de gedeelde stappen gelijk hebben.

## Hoe de handleiding is gemaakt en gecontroleerd

Ook de handleiding zelf is gecontroleerd:

- De schrijfregels en de regels voor beelden komen uit het onderzoek "Hoe schrijf je een uitstekende handleiding met uitstekende beelden". Een tweede onderzoek gaf regels voor titels, tabellen, vaktaal, tekens en [borden](naslag/begrippen.md#bord).
- De eigenaar gaf in december 2026 feedback. Die leidde tot besluiten over titels, rollen per werkproces, git en de tekens in de beelden.
- Elke pagina is gecontroleerd met de taalchecker van de repository, op taalniveau B1 voor Nederlands: gewone, goed te begrijpen taal.
- Elk getal in de handleiding is vergeleken met de procesbestanden.
- Elk diagram is gemaakt met een script en gecontroleerd op overlap.
- De site is bekeken in een browser op 1440, 768, 390 en 320 pixels breed. Diagrammen staan op ware grootte, met tekst van minstens 14 pixels.
- Een zelfcontrole met de checklist van dat onderzoek, en een onafhankelijke review met een taaktest van 48 vragen. Bij een taaktest zoekt een lezer het antwoord op elke vraag in de handleiding.

## Wat de handleiding nog niet kan zeggen

Niet alles is getest of bewezen. Houd rekening met deze grenzen:

- Er is geen taaktest met echte gebruikers gedaan. De checklist vraagt dat wel voor een release van de handleiding.
- De werkprocessen zijn een ontwerp. Er is geen meting van teams die ermee werken.
- Bewijs bestaat voor losse gewoontes: kleine stappen, limieten op [werk in uitvoering](naslag/begrippen.md#werk-in-uitvoering) en review door een ander. Er is geen bewijs dat één proces beter is dan een ander.
- Voor het autonome proces is er geen studie. Geen onderzoek testte een keten met een mens alleen aan het begin en het eind.
- Sommige namen in trackers zijn niet gecontroleerd, bijvoorbeeld de statussoorten van Linear. De beheerder controleert ze bij het inrichten.
- De illustraties zijn gemaakt door een beeldmodel. Ze tonen geen stappen, maar ze bevatten wel tekens met een betekenis: de [AI-agent](naslag/begrippen.md#ai-agent) en de zeshoek van een besluit. De alt-tekst van elke illustratie legt die tekens uit. De stijlgids vraagt beelden zonder mensen. De eigenaar vroeg wel om mensen, dus deze handleiding wijkt daarin af.
