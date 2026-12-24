# Werkprocessen met AI-agents: de handleiding

Dit is de Nederlandse handleiding over werkprocessen met AI-agents. De handleiding legt uit hoe een team samenwerkt met AI-agents. Je leest over de backlog, de overdracht, de rollen en vijf werkprocessen. Er zijn ook stappen voor Git.

De handleiding staat als website op GitHub Pages: <https://charmedme.github.io/werkprocessen-handleiding/>.

## Wat staat waar

| Map of bestand | Wat erin staat |
|----------------|----------------|
| `nl/` | De pagina's in Markdown. |
| `nl/specs/` | De beschrijving van elk diagram in JSON. |
| `nl/img/` | De diagrammen als SVG. Het script in `tools/diagrams/` maakt deze bestanden. |
| `illustraties/` | De 12 illustraties als PNG, 1200 pixels breed. |
| `tools/build_site.py` | Het script dat de website bouwt. |
| `tools/linkcheck.py` | Het script dat elke link in de website controleert. |
| `tools/doccheck.py` | Het script dat de taal controleert. Dit is een kopie. De bron staat in de repository maikelsoft-skills. |
| `tools/diagrams/` | Het script dat de diagrammen maakt. |
| `tests/` | De tests van `linkcheck.py` en van het script dat de diagrammen maakt. |
| `ontwerp/` | De ontwerpen van de vijf werkprocessen in het Engels. De handleiding is op deze ontwerpen gebaseerd. Zie [ontwerp/README.md](ontwerp/README.md). |
| `.github/workflows/` | De stappen die GitHub uitvoert bij een wijziging. |

## Wat je nodig hebt

- Python 3.12 of nieuwer. Je hebt geen andere pakketten nodig.
- Git.

## De website op je eigen computer bouwen

Doe deze stappen in de hoofdmap van de repository.

1. Controleer de taal van de pagina's:

   ```sh
   python3 tools/doccheck.py --level standard nl/*.md nl/*/*.md
   ```

   Los elke fout op. Een waarschuwing is geen fout.
2. Bouw de website:

   ```sh
   python3 tools/build_site.py
   ```

   Het script zet de website in de map `site/`. Aan het einde toont het script een lijst `missing`. Die lijst moet leeg zijn.
3. Controleer de links:

   ```sh
   python3 tools/linkcheck.py site
   ```

4. Voer de tests uit:

   ```sh
   python3 -m unittest discover -s tests
   ```

5. Bekijk de website in je browser:

   ```sh
   python3 -m http.server 8000 --directory site
   ```

   Open daarna <http://localhost:8000/>. Stop de server met Ctrl+C.

## Een diagram opnieuw maken

Je verandert een diagram in het JSON-bestand in `nl/specs/`. Daarna maak je de SVG opnieuw:

```sh
cd tools
python3 -m diagrams.build ../nl/specs/overzicht.json --out ../nl/img
```

Het script meldt elk probleem dat het vindt. Zet de nieuwe SVG samen met het JSON-bestand in je commit. GitHub maakt de diagrammen niet zelf.

## Zo komt een wijziging online

1. Maak een branch en zet je wijziging erin.
2. Open een pull request naar `main`.
3. GitHub voert de controles uit van `.github/workflows/check.yml`: de taal, de bouw, de links en de tests.
4. Als alle controles goed zijn, voeg je de pull request samen met `main`.
5. GitHub voert dan `.github/workflows/deploy.yml` uit. Deze workflow doet dezelfde controles opnieuw. Als alles goed is, zet de workflow de nieuwe website online.

Je kunt de website ook met de hand opnieuw online zetten. Ga in GitHub naar **Actions**, kies **Deploy naar GitHub Pages** en klik op **Run workflow**.

## Licentie

De handleiding valt onder de MIT-licentie. Zie het bestand [LICENSE](LICENSE). De iconen in de diagrammen komen van Lucide. De licentie van deze iconen staat in [tools/diagrams/LICENSES.md](tools/diagrams/LICENSES.md).
