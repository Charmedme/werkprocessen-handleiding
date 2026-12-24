---
type: handleiding
eigenaar: beheerder van de plugin work-process
gecontroleerd: 2026-12-20
versie: ontwerp van de werkprocessen (20 december 2026), plugin work-process (gepland)
nav: Een wijziging terugdraaien
---

# Een wijziging terugdraaien

> **In het kort**
>
> * Wie: de [Release Manager](../naslag/begrippen.md#release-manager) of de [pipeline](../naslag/begrippen.md#pipeline), en bij een [hotfix](../naslag/begrippen.md#hotfix) de [incident-eigenaar](../naslag/begrippen.md#incident-eigenaar). Nooit de [agent](../naslag/begrippen.md#ai-agent).
> * Wanneer: de [controle na de release](../naslag/begrippen.md#controle-na-de-release) is rood, of een gemergde wijziging moet weg.
> * Standaard: eerst een rollback, daarna een fix vooruit: een nieuwe fix lost de oorzaak op. Een revert kan ook.
> * Resultaat: productie werkt weer, en [main](../naslag/begrippen.md#main) bevat de fix of de revert.

Soms gaat een release mis, of moet een wijziging weer weg. Dan wil je snel weten wat je doet en wie het doet. Deze pagina leidt je erdoorheen.

Twee woorden zijn hier belangrijk. Een rollback zet productie terug op de vorige versie. Dat is de vorige tag. Een revert is een nieuwe commit die een eerdere commit ongedaan maakt. De geschiedenis blijft daarbij staan.

## Eerst een rollback, daarna een fix of een revert

Na een rollback kies je hoe je verder gaat. De tabel toont de twee keuzes. Je typt een [beslissingswoord](../naslag/begrippen.md#beslissingswoord) met de [key](../naslag/begrippen.md#key) van het [item](../naslag/begrippen.md#item).

| Keuze | Wat je typt | Wat er met het item gebeurt | Wat er met main gebeurt |
|---|---|---|---|
| Fix vooruit (standaard) | `rollback <key>` | Het item blijft in zijn kolom, met de [vlag](../naslag/begrippen.md#vlag) "rolled back" (teruggedraaid) | Main houdt de wijziging. Een nieuw, gekoppeld [bug-item](../naslag/begrippen.md#bug) lost de oorzaak op. |
| Revert | `rollback <key> revert` | Het item gaat naar **[Removed](../naslag/begrippen.md#removed)**, met de reden "rolled back" | Een revert als nieuwe pull request haalt de wijziging van main |

Bij een fix vooruit gaat het item bij de volgende Go samen met de fix live. De Go is het besluit van de Release Manager dat een wijziging live mag. Go is hier geen programmeertaal. Zolang de vlag op het item staat, krijgt een release geen Go zonder de fix of de revert. Is de fix na 2 werkdagen niet gemerged? Dan vraagt het [bordoverzicht](../naslag/begrippen.md#bordoverzicht) om een revert.

Na een revert komt het werk alleen terug als een nieuw item, met een nieuwe branch.

Kies je de revert? Dan volg je de stappen hieronder.

## Een revert als nieuwe pull request

![Een revert. Drie rijen: main, feat-K12 en revert-K12. K12 gaat met squash naar main. De revert gaat met een nieuwe pull request naar main.](../img/git-revert.svg "Een revert: een nieuwe commit draait K12 terug, via een eigen pull request.")

Het diagram toont drie rijen: main, feat-K12 en revert-K12. K12 komt met een squash op main. Daarna komt ander werk op main. Op revert-K12 staat een vierkant: de revert van K12. Die revert gaat met een nieuwe pull request en een squash naar main. Het andere werk blijft staan.

1. Typ als Release Manager `rollback <key> revert`. Bij een hotfix doet de incident-eigenaar dit.
2. Laat de pipeline of een persoon productie terugzetten op de vorige tag.
3. Open de revert als nieuwe pull request. Op GitHub maakt een revert van een gemergde pull request zo'n nieuwe pull request.
4. Laat een andere developer de revert reviewen en samenvoegen.
5. Controleer dat het item naar **Removed** gaat.

Kwam het item met een squash op main, als één commit? Dan draait de revert één commit terug. Kwam het met een merge commit, een commit met twee ouders? Gebruik dan `git revert -m 1 <merge commit>`. Bij een merge commit weet git niet zelf welke ouder de hoofdlijn is. Met `-m 1` kies je de eerste ouder: main.

## Een branch na een revert opnieuw mergen

Na een revert van een merge commit denkt git dat de commits van de branch al op main staan. Dat de revert ze weer weghaalde, telt git niet mee. Merge je dezelfde branch later opnieuw? Dan komen alleen de nieuwe commits mee. De teruggedraaide commits komen niet terug.

Er zijn twee uitwegen:

- **Een revert van de revert.** Je draait de revert zelf terug. Dan komen alle oude wijzigingen in één keer terug, ook de fout waarvoor je de revert deed. Los die fout dus eerst op.
- **Nieuwe commits.** Je bouwt het werk opnieuw op, met nieuwe commits.

In deze werkprocessen kies je de tweede uitweg. Het werk komt terug als een nieuw item met een nieuwe branch.

Werk ook na een fix vooruit niet verder op de oude branch na een [squash](../naslag/begrippen.md#squash). De oude commits kunnen dan terugkomen als conflicten. Start de fix op een nieuwe branch `fix/<key>-<slug>` van main.

## In het autonome proces

In het [autonome proces](../werkprocessen/autonoom.md) komt niets op main voor de Go. Daarom gaat terugdraaien daar anders.

- Is de controle na de release rood, dan zet de pipeline productie terug. Het item gaat naar **Removed**. Het werk komt terug als een nieuw verzoek, met een nieuwe intake.
- Ging de wijziging live voordat de git-server hem op main samenvoegde? Dan heeft main de wijziging nooit gehad. Er valt dan niets terug te draaien op main.
- Voegde de git-server de wijziging na de Go op main samen, maar ging hij nog niet live? Dan is de revert een nieuwe pull request met de goedkeuring van de Release Manager. Deze regel ligt nog niet vast en kan nog veranderen.

## Controleren of het werkt

- De controle na de rollback is groen.
- Het item staat in **Removed**, of heeft de vlag "rolled back" en een gekoppeld bug-item.
- `git log --oneline main` toont de revert als eigen regel.

Bronnen:

- [git-scm.com, git revert](https://git-scm.com/docs/git-revert)
- [git, Revert a faulty merge](https://github.com/git/git/blob/HEAD/Documentation/howto/revert-a-faulty-merge.adoc)
- [GitHub Docs, Reverting a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/reverting-a-pull-request)
- Ontwerp van de werkprocessen: de git-regels per werkproces. Ook de regels voor rollback in alle werkprocessen, en het besluit van de eigenaar over de integratiemethode.

## Lees verder

- [Bug en hotfix per werkproces](bug-en-hotfix.md)
- [Een integratiemethode kiezen](integratiemethode.md)
