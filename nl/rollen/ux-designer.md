---
type: uitleg
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: UX Designer
---

# UX Designer: wat je doet en wat je beslist

> **In het kort**
>
> * Je ontwerp komt na de [overdracht](../naslag/begrippen.md#overdracht), niet ervoor.
> * Een [item](../naslag/begrippen.md#item) met "UI work: yes" wacht op jouw goedkeuring van het ontwerp.
> * De agent maakt de ontwerpspec, de mockups en de review. Jij keurt goed.

Hier lees je wat je als UX Designer doet en beslist, in elk deel van het werk. Je ziet ook wat de agent voor je voorbereidt.

## Wat je doel is

Je ontwerpt hoe een gebruiker zijn doel bereikt: de stappen, de schermen en elke toestand van een scherm.

## In welke werkprocessen je deze rol hebt

Deze rol hoort niet in elk [werkproces](../naslag/begrippen.md#werkproces). De tabel van de rollen op elke pagina van een werkproces is leidend. Onder Nodig zie je of een werkproces de rol eist. Verplicht betekent: de rol moet er zijn. Optioneel betekent: je team kiest zelf.

| Werkproces | Nodig | Wat de rol daar doet |
|---|---|---|
| [Kanban](../werkprocessen/kanban.md#rollen-in-kanban) | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| [Scrum met AI](../werkprocessen/scrum-ai.md#rollen-in-scrum-met-ai) | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| [Scrumban](../werkprocessen/scrumban.md#rollen-in-scrumban) | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| [Standaard Agile](../werkprocessen/agile.md#rollen-in-standaard-agile) | Optioneel | Keurt het UX-ontwerp goed, alleen bij een item met schermwerk. |
| [Autonoom](../werkprocessen/autonoom.md#rollen-in-autonoom) | Niet van toepassing | Bestaat niet. Een nieuw schermontwerp past niet in dit werkproces. |

Nu volg je een item door het werk: eerst [het backlog-deel](../02-de-backlog.md), dan [de overdracht](../03-de-overdracht.md), daarna de [fasen van het bouwen](../01-hoe-het-werkt.md#hoe-de-stappen-in-fasen-vallen). Een fase is een deel van het werk met een Engelse naam, zoals Design, Build of Release.

## Wat je doet in het backlog-deel

- Alleen bij een schermwijziging: een snel prototype voor één productvraag.
- Wie het [verfijnen](../naslag/begrippen.md#verfijnen) nakijkt, zet "UI work: yes" op het item als het item schermwerk heeft.

## Wat je doet bij de overdracht

- Je keurt niets goed bij de overdracht. Het [signaal](../naslag/begrippen.md#signaal) "UI work: yes" zegt dat jouw [beslismoment](../naslag/begrippen.md#beslismoment) later komt.

## Wat je doet na de overdracht

| Fase | Wat jij doet | Wat de agent doet |
|---|---|---|
| Design | Je keurt het ontwerp goed met `design <key>`. | De agent maakt de ontwerpspec met een bron per keuze, mockups van elke toestand en voorbeelden voor de [Product Owner](../naslag/begrippen.md#product-owner). |
| Build | Je beantwoordt vragen over het ontwerp. | De agent bouwt de schermen uit het goedgekeurde ontwerp. |
| Verify | Je beslist hoe ernstig een bevinding is. | De agent controleert de gebouwde schermen op 3 breedtes, met een toegankelijkheidscheck. |
| Learn | Je kiest welke bevinding over gebruik een item wordt. | De agent verzamelt de bevindingen. |

## Wat je beslist

- de goedkeuring van het ontwerp
- hoe ernstig een bevinding is

Je woorden, de beslissingswoorden die jij typt: `design <key>`, `change <tekst>` (maximaal 2 rondes: je vraagt hooguit twee keer een wijziging). Alle woorden staan in [Beslissingswoorden](../naslag/beslissingswoorden.md).

Wil je snel weten wat je nu moet doen? Zoek je situatie in de volgende tabel.

## Wat doe je in welke situatie?

Onder Volgende kolom zie je waar het item daarna op het [bord](../naslag/begrippen.md#bord) staat. Geen betekent: het item blijft waar het is.

| Situatie | Wat je doet | Waar het staat | Volgende kolom |
|---|---|---|---|
| Een item met "UI work: yes" is opgepakt | Bekijk het ontwerp en typ `design <key>` | De ontwerpspec in de werkmap van het item | Geen (blijft in de bouwkolom) |
| Een [developer](../naslag/begrippen.md#developer) stelt een vraag over het ontwerp | Beantwoord de vraag | Een reactie op het item | Geen |
| De UX-review vindt iets | Bepaal hoe ernstig de bevinding is | Het bestand `ux-review.md` in de werkmap | Geen |

Na je goedkeuring zet de agent de regel "Approved:" in de ontwerpspec. Een nieuwe bevinding van de UX-review wordt een item in [Backlog](../naslag/begrippen.md#backlog).

## Wat de agent voor je doet

Wat de agent per fase doet, staat in de tabel [Wat je doet na de overdracht](#wat-je-doet-na-de-overdracht). Daarnaast doet de agent dit voor je:

- maakt een klikbaar prototype

## De commando's die je gebruikt

| Commando | Waarvoor |
|---|---|
| `/ux-design:ux-design` | Het ontwerp van een item maken |
| `/ux-design:ux-review` | Gebouwde schermen controleren |
| `/ux-design:ux-prototype` | Een klikbaar prototype maken |
| `/ux-design:ux-states` | Alle toestanden van een scherm |
| `/ux-design:ux-setup` | De ontwerptools van het project vastleggen |

Een commando met "(gepland)" bestaat nog niet.

## Deze rol combineren met andere rollen

In een team van 2 tot 3 mensen doet een agent het werk. Een persoon keurt goed: de Product Owner of een ontwerper van buiten. In een team van 4 tot 9 mensen is UX Designer een aparte rol.

<details>
<summary>Namen van deze rol in de werkprocessen</summary>

In het [procesbestand](../naslag/begrippen.md#procesbestand) `.claude/process.json` heeft elke rol een korte naam, zoals `po` (Product Owner), `dev` (developer) of `designer` (UX Designer).

In Kanban, Scrum met AI, Scrumban en Agile heet de rol in het procesbestand `designer`. Het autonome proces heeft geen ontwerper: een item met nieuw schermontwerp past niet in dat proces.

</details>

## Lees verder

- [Rollen en hun taken](../04-rollen.md)
- [Het backlog-deel](../02-de-backlog.md)
- [De overdracht](../03-de-overdracht.md)
