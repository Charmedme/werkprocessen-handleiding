---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een werkproces kiezen
---

# Een werkproces kiezen

![Een team staat bij een splitsing van vijf gekleurde paden, één per werkproces.](illustraties/05ChooseProcess.png)

> **In het kort**
>
> * Drie vragen geven je [werkproces](naslag/begrippen.md#werkproces). Autonoom kies je alleen zelf.
> * Het [backlog-deel](naslag/begrippen.md#backlog-deel) en de [overdracht](naslag/begrippen.md#overdracht) zijn in elk werkproces gelijk. Je kiest alleen het [ontwikkeldeel](naslag/begrippen.md#ontwikkeldeel).
> * Je kunt later wisselen met de [wizard](naslag/begrippen.md#wizard) `/setup`. [Backlog](naslag/begrippen.md#backlog), [Refining](naslag/begrippen.md#refining) en Ready blijven dan gelijk.

Elke repository volgt één werkproces. Op deze pagina vind je het werkproces dat bij jullie past. Eerst beantwoord je drie vragen. Daarna zet je de vijf werkprocessen naast elkaar, zodat je ziet waarin ze verschillen.

## Drie vragen om een werkproces te kiezen

Beantwoord de vragen in deze volgorde. Stop bij het eerste ja. Dit zijn ook de regels waarmee de wizard een werkproces aanraadt.

1. **Werk je alleen?** Kies dan [Kanban](werkprocessen/kanban.md).
2. **Heb je 2 tot 9 mensen, en werkt je [tracker](naslag/begrippen.md#tracker) met [sprints](naslag/begrippen.md#sprint) of [iteraties](naslag/begrippen.md#iteratie)?** Kies dan [Scrum met AI](werkprocessen/scrum-ai.md).
3. **Doet je team nu [Scrum](naslag/begrippen.md#scrum), en komt er meer dan één spoedgeval per week?** Kies dan [Scrumban](werkprocessen/scrumban.md).

Is het antwoord drie keer nee? Kies dan [Standaard Agile](werkprocessen/agile.md). Dat is het lichtste werkproces. Autonoom staat niet in deze vragen: lees [Het autonome proces](#het-autonome-proces-alleen-als-je-het-zelf-kiest).

## De vijf werkprocessen naast elkaar

Heb je een werkproces gevonden? Kijk dan in de tabel of het echt bij je team past.

| Kenmerk | Kanban | Scrum met AI | Scrumban | Standaard Agile | Autonoom |
|---|---|---|---|---|---|
| Ritme | Doorlopend, zonder vaste periode | Vaste sprint van 1 week (2 tot 3 mensen) of 2 weken (4 tot 9 mensen) | Doorlopend, met een review om de 2 weken | Vaste iteratie van 1 week (1 tot 3 mensen) of 2 weken (4 tot 9 mensen) | Doorlopend, zonder vaste periode |
| Teamgrootte | 1 tot 9 mensen | 2 tot 9 mensen | 1 tot 9 mensen | 1 tot 9 mensen | Geen grootte vastgelegd, ook alleen |
| [Kolomlimieten](naslag/begrippen.md#kolomlimiet) | Op elke [kolom](naslag/begrippen.md#kolom) van [Next](naslag/begrippen.md#next) tot en met Ready to release | Op In progress (met Blocked) en op In review | Op elke kolom van Design tot en met Release, en op het totaal | Op In progress en op In review | Op elke kolom van Building tot en met Releasing |
| Dagelijks moment | Kanban-overleg | [Daily Scrum](naslag/begrippen.md#daily-scrum) | Bordoverleg | Dagelijkse check | Dagoverzicht, zonder vergadering |
| Betekenis van [Done](naslag/begrippen.md#done) | Live | Samengevoegd (live heet [Released](naslag/begrippen.md#released)) | Live | Live | Live |
| Verplichte rollen | [Product Owner](naslag/begrippen.md#product-owner), [developer](naslag/begrippen.md#developer), [reviewer](naslag/begrippen.md#reviewer), [Flow lead](naslag/begrippen.md#flow-lead), [Release Manager](naslag/begrippen.md#release-manager) en [AI-agent](naslag/begrippen.md#ai-agent) | Product Owner, developers, reviewers, [Scrum Master](naslag/begrippen.md#scrum-master), Release Manager en AI-agent | Product Owner, developer, reviewer, Flow lead, Release Manager en AI-agent | Product Owner, developer, reviewer, Release Manager en AI-agent | [Aanvrager](naslag/begrippen.md#aanvrager), [proceseigenaar](naslag/begrippen.md#proceseigenaar), DevOps Engineer, Release Manager en AI-agent |
| [Beslismomenten](naslag/begrippen.md#beslismoment) per klein [item](naslag/begrippen.md#item) (aantal) | 5 | 5 | 5 | 5 | 2 |
| Past bij je als | Je werk steeds binnenkrijgt | Je één doel per sprint wilt | Je van Scrum naar doorlopend werken gaat | Je het minste proces wilt | Je weinig mensen in de keten wilt |

De vijf momenten per item zijn: doel, ready, plan, openen van de [pull request](naslag/begrippen.md#pull-request) en review. De planning of het [aanvullen](naslag/begrippen.md#aanvullen) en de Go tellen apart, want die gelden voor een groep items. Bij het oppakken typt een persoon het [beslissingswoord](naslag/begrippen.md#beslissingswoord) `commit`. Dat is geen git-commit.

Het autonome proces heeft twee momenten: de [intake](naslag/begrippen.md#intake) en de Go. De verplichte rollen zijn die van het ontwerp van de [plugin](naslag/begrippen.md#plugin). In Kanban zelf is geen rol verplicht. Hoe elk werkproces een item kiest en start, lees je in [Hoe elk werkproces een klaar item oppakt](#hoe-elk-werkproces-een-klaar-item-oppakt).

## Het autonome proces: alleen als je het zelf kiest

Eén werkproces komt niet uit de drie vragen. De wizard raadt [Autonoom](werkprocessen/autonoom.md) nooit aan. Een mens beslist daar alleen bij de intake en bij de Go. Bij een [hotfix](naslag/begrippen.md#hotfix) keurt de Release Manager ook het onderzoek goed.

> **Let op**
>
> Kies Autonoom alleen voor kleine, duidelijke verzoeken zonder hoog risico. De wizard weigert het als een voorwaarde ontbreekt. Een voorwaarde is bijvoorbeeld dat je git-server kan eisen dat een mens de Go geeft. Een item met beveiliging, persoonsgegevens, inloggen of geld kan niet zonder toezicht. De proceseigenaar bouwt het met de agent in een [sessie met toezicht](naslag/begrippen.md#sessie-met-toezicht), in dezelfde repository. Ook een hotfix blijft in het autonome proces.

## Hoe elk werkproces een klaar item oppakt

Vanaf **Ready** verschillen de werkprocessen. Hier zie je hoe het team in elk werkproces een klaar item kiest en start. Bij elk oppakken draait de [ready-check](naslag/begrippen.md#ready-check) opnieuw, want het item kan dagen oud zijn.

| Werkproces | Hoe het team het item oppakt | Wie beslist |
|---|---|---|
| [Kanban](werkprocessen/kanban.md) | Bij het aanvullen zet de Product Owner items in **Next**. Daarna start een developer een item uit **Next** als er plek is. | De Product Owner kiest. De developer start. |
| [Scrum met AI](werkprocessen/scrum-ai.md) | In de [Sprint Planning](naslag/begrippen.md#sprint-planning) kiezen de developers items voor het sprintdoel. Daarna start een developer een item uit de [Sprint Backlog](naslag/begrippen.md#sprint-backlog). | De developers kiezen. De Product Owner doet mee. |
| [Scrumban](werkprocessen/scrumban.md) | Bij een vrije plek neemt een developer het bovenste item uit Ready. Daarna start de developer het item. | Niemand kiest vooraf. De Product Owner bepaalt de volgorde van Ready. De developer start. |
| [Standaard Agile](werkprocessen/agile.md) | In de iteratieplanning kiezen de developers items voor de iteratie. Daarna start een developer een item uit de iteratie. | De Product Owner bepaalt de volgorde. De developers kiezen. |
| [Autonoom](werkprocessen/autonoom.md) | Bij een vrije plek neemt een agent het bovenste item dat zonder toezicht kan. Daarna bouwt de agent het item. | Niemand kiest. De intake gaf de toestemming. |

Wat in elk werkproces gelijk is, staat in [De weg van een verzoek naar productie](01-hoe-het-werkt.md). Dat zijn het backlog-deel, de overdracht, de beslismomenten en een mislukte [controle na de release](naslag/begrippen.md#controle-na-de-release).

<details>
<summary>Van werkproces wisselen</summary>

Past je werkproces later niet meer, dan kun je wisselen.

1. Wacht tot het einde van een sprint of iteratie, als je werkproces die heeft.
2. Start `/setup process` en kies het nieuwe werkproces.
3. Laat een [code-eigenaar](naslag/begrippen.md#code-eigenaar) de pull request met de wijziging goedkeuren.

Backlog, Refining en Ready hoeven niet om. Open items gaan naar de passende kolom van het nieuwe werkproces. Staat een kolom boven de nieuwe limiet, dan pakt niemand nieuw werk tot er weer plek is. De geschiedenis van de items blijft bewaard.

</details>
