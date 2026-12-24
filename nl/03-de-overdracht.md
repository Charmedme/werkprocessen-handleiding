---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: De overdracht
---

# De overdracht

![Een Product Owner schuift een kaart met een zeshoekig teken over een stippellijn naar een developer.](illustraties/11Handover.png)

> **In het kort**
>
> * De [overdracht](naslag/begrippen.md#overdracht) is één stap, in elk [werkproces](naslag/begrippen.md#werkproces) gelijk: van **[Refining](naslag/begrippen.md#refining)** naar **Ready**.
> * Alleen de [Product Owner](naslag/begrippen.md#product-owner) zegt `ready`. Met dat woord zegt de Product Owner: dit [item](naslag/begrippen.md#item) is klaar om te bouwen. Een agent of de [Business Analyst](rollen/business-analyst.md) die het item schreef, doet dat nooit.
> * Vindt een [developer](naslag/begrippen.md#developer) later een gat in het item, dan gaat het item terug naar **Refining**.

De overdracht is het moment waarop een item van het [backlog-deel](naslag/begrippen.md#backlog-deel) naar het [ontwikkeldeel](naslag/begrippen.md#ontwikkeldeel) gaat. Op deze pagina lees je wat er dan moet kloppen, wie beslist en wat de developer krijgt. Je leest ook wat er gebeurt als een developer later een gat vindt.

## De overdracht in één overzicht

Eerst zie je de belangrijkste gegevens van de overdracht bij elkaar.

| Onderdeel | Waarde |
|---|---|
| Van en naar | **Refining** naar **Ready** |
| Voor welke items | [Story](naslag/begrippen.md#story), [bug](naslag/begrippen.md#bug), [klus](naslag/begrippen.md#klus) (chore) en [spike](naslag/begrippen.md#spike) |
| Wie beslist | De Product Owner, of de vaste vervanger met naam |
| Wat de Product Owner typt | `ready <key>`, als antwoord op "Is dit item klaar om te bouwen?" |
| Wie verplaatst het item | De verplaatsstap (gepland): het deel van de [plugin](naslag/begrippen.md#plugin) dat het item verplaatst, direct na het besluit |
| [Harde check](naslag/begrippen.md#harde-check) | Het script `readycheck.py` geeft geen fout, en het besluit van de Product Owner is vastgelegd in het [logboek van besluiten](naslag/begrippen.md#logboek-van-besluiten) |
| Limiet | Geen. Ready weigert nooit een goedgekeurd item, ook niet boven de [verfijnstop](naslag/begrippen.md#verfijnstop). |

![De overdracht van boven naar beneden: ready-check, tekst en uitslag, ready van de Product Owner, overdracht.](img/overdracht.svg "De overdracht: de agent controleert, de Product Owner zegt ready.")

De agent draait de ready-check en toont de tekst met de uitslag. De Product Owner zegt ready, of vraagt een wijziging. Daarna schrijft de agent de overdracht op het item en staat het in Ready.

## Wat er moet kloppen voor ready

Voordat de Product Owner ready zegt, kijkt de agent of het item compleet is. De agent controleert acht punten. Zeven punten controleert het script. Het laatste punt is het besluit van een persoon.

1. **Het item is compleet.** Een story of bug heeft [acceptatiecriteria](naslag/begrippen.md#acceptatiecriterium) en een [Behaviour spec](naslag/begrippen.md#behaviour-spec) zonder fouten. Een klus heeft een tabel met minstens één check. Een spike heeft een vraag, een tijdslimiet en een besluitregel.
2. **Het item is klein genoeg.** Het item heeft maximaal 8 criteria en 7 regels. Een groter item splitst de Product Owner eerst.
3. **Er is geen open vraag.** Elk antwoord van de Product Owner staat in de criteria of de spec.
4. **Het item bestaat.** Het heeft een [key](naslag/begrippen.md#key), een type, een plek in de volgorde en een klasse van service. De klasse zegt hoe dringend het item is (standaard is "standard"). Een kind-item (een story onder een [feature](naslag/begrippen.md#feature) of [epic](naslag/begrippen.md#epic)) heeft een link naar zijn [ouder-item](naslag/begrippen.md#ouder-item).
5. **De [route](naslag/begrippen.md#route) klopt.** De route is story, bug, klus of spike. Een feature of epic gaat zelf niet naar Ready. Elk kind-item gaat apart door de overdracht.
6. **De signalen staan erop.** Een signaal is een ja-of-neeregel die zegt welk besluit later komt. Het item zegt "UI work: yes" of "no": heeft het item schermwerk? En het zegt "Architecture signal: yes" of "no": raakt het item de opbouw van het systeem?
7. **De Product Owner keurde de tekst goed.** De Product Owner typte `ready <key>` in een eigen bericht, na de vragen van het [verfijnen](naslag/begrippen.md#verfijnen).
8. **Het [label](naslag/begrippen.md#label) is `spec:ready`.** De reactie van de overdracht bevat de vingerafdruk van de Behaviour spec. Een script berekent die code uit de tekst. Verandert de tekst, dan verandert de code.

> **Let op**
>
> De checklist vraagt geen schatting, geen UX-ontwerp, geen technisch ontwerp en geen developer met naam. Die komen na de overdracht. Een item dat op een ander item wacht, staat in Ready met de [vlag](naslag/begrippen.md#vlag) "geblokkeerd".

## Wat de Product Owner ziet en beslist

Klopt de checklist, dan is het woord aan de Product Owner. De agent stuurt één eigen bericht van maximaal 25 regels plus de tekst van het item. Het bericht bevat de tekst of de wijzigingen, de uitslag van elke check en de signalen. Bij een nieuw item staat er ook een samenvatting van wat de agent in de [tracker](naslag/begrippen.md#tracker) zet.

| De Product Owner typt | Wat er gebeurt |
|---|---|
| `ready <key>` | Het item is goedgekeurd en gaat naar **Ready**. |
| `change <tekst>` | Het item is niet goedgekeurd. De agent past het item aan. |
| `split <key>` | De agent splitst het item. Elk nieuw item begint in **[Backlog](naslag/begrippen.md#backlog)**. |
| `park <key>` | Het item gaat terug naar **Backlog**. |
| `remove <key> <reden>` | Het item gaat naar **[Removed](naslag/begrippen.md#removed)**. |

Als de Product Owner niet antwoordt, blijft het item in **Refining**. Na één werkdag staat het in het [bordoverzicht](naslag/begrippen.md#bordoverzicht) onder "wacht op een persoon". Bij een feature met stories mag de Product Owner alles in één keer goedkeuren: `ready <key> <key> ...`.

## Wat de overdracht vastlegt

Zegt de Product Owner ready, dan legt de overdracht vijf dingen vast:

1. Het label `spec:ready` op het item.
2. De regel "Approved: <naam> (Product Owner, <datum>, <bewijs>)" in het item. De agent kopieert die regel uit het besluit. Het bewijs verwijst naar de plek waar het besluit staat. Een voorbeeld is de reactie `ready SHOP-12` op het item.
3. De [kolom](naslag/begrippen.md#kolom) **Ready** op het [bord](naslag/begrippen.md#bord).
4. Eén reactie op het item met de titel "Ready for development". Daarin staan het type, de klasse, het aantal criteria en regels en de vingerafdruk. Ook de signalen en de links naar besluiten en het [flowbestand](naslag/begrippen.md#flowbestand) staan erin.
5. Een regel in het logboek van besluiten (`.work-process/decisions.jsonl`).

## Wat de developer krijgt

Daarna kan de developer beginnen. De developer krijgt:

- het item met de criteria en de Behaviour spec, het label `spec:ready` en de regel "Approved:"
- de reactie van de overdracht
- het ouder-item en de gekoppelde items, één niveau diep
- de besluiten van de Product Owner over het item
- het flowbestand met het verzoek, de antwoorden over het doel en de feiten

De eerste stappen van het bouwen zijn in elk proces gelijk. De agent leest het item, kopieert de Behaviour spec en berekent de vingerafdruk opnieuw. Verschillen de twee vingerafdrukken, dan is het item na de goedkeuring veranderd. De bouw stopt dan en het item gaat terug.

## De weg terug als er een gat is

Soms vindt een developer toch een gat in het item. Dan is er een vaste [weg terug](naslag/begrippen.md#weg-terug).

![Vijf stappen terug: gat gevonden, developer stuurt terug, agent past aan, Product Owner zegt opnieuw ready.](img/weg-terug.svg "De weg terug gaat altijd naar Refining. De Product Owner keurt daarna opnieuw goed.")

Het diagram toont de weg terug van links naar rechts. De developer stuurt het item terug. De agent past het item aan in **Refining**. De Product Owner zegt opnieuw ready.

| Wat de developer vindt | Wat er gebeurt |
|---|---|
| Een vraag, en het antwoord verandert geen regel | De agent zoekt eerst in de besluiten. Anders gaat één vraag naar de Product Owner. Het item houdt zijn plek en krijgt de vlag "waiting for Product Owner" (wacht op de Product Owner). |
| Het antwoord verandert een regel, of een regel ontbreekt | De developer typt `return <key> <reden>`. Het item gaat naar **Refining**. De Product Owner keurt opnieuw goed. |
| Het item is te groot | De developer typt `return <key> <reden>`. Het item gaat naar **Refining**. Daar keurt de Product Owner de splitsing goed. |
| Het gat zit al in een item in Ready | Het item gaat terug naar **Refining**, voordat iemand het oppakt. |
| Een fout in andere code | Geen weg terug. De developer kiest: in deze [run](naslag/begrippen.md#run) oplossen of een nieuw item. |

Een teruggestuurd item komt ook in **Refining** als die kolom vol is. Er start dan geen nieuw verfijnwerk tot er weer plek is. De [branch](naslag/begrippen.md#branch) en het werk blijven bestaan.

## Wat er na de overdracht gebeurt

Vanaf **Ready** verschillen de processen. Bij elk oppakken draait de [ready-check](naslag/begrippen.md#ready-check) opnieuw. Hoe elk werkproces een item oppakt, staat in [Een werkproces kiezen](05-kies-je-werkproces.md#hoe-elk-werkproces-een-klaar-item-oppakt).

<details>
<summary>De ene uitzondering: een hotfix</summary>

Een [hotfix](naslag/begrippen.md#hotfix) gaat niet door Refining en Ready, want productie is nu geraakt. Daarom beslist de incident-eigenaar, niet de Product Owner. De incident-eigenaar is de persoon die bij een [incident](naslag/begrippen.md#incident) beslist. De incident-eigenaar typt `expedite <key>`: daarmee krijgt de hotfix voorrang. Er mag maar één hotfix tegelijk lopen. De Product Owner hoort het daarna.

Lees [Een hotfix uitbrengen](howto/hotfix.md) en [Bug en hotfix per werkproces](git/bug-en-hotfix.md).

</details>
