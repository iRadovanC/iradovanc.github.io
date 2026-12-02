# Aleš si jde pro Clauda

Samostatná 3D plošinovka v HTML, CSS a JavaScriptu s Three.js. V prohlížeči potřebuje WebGL 2. Všechny herní soubory včetně enginu a médií jsou uložené v adresáři `dist`.

## Spuštění

V této složce spusť:

```powershell
python -m http.server 8175 --bind 127.0.0.1 --directory dist
```

Otevři [místní hru](http://127.0.0.1:8175/).

| Klávesa | Akce |
|---|---|
| A / D | Pohyb |
| Space nebo W | Skok |
| Šipky | Míření v krocích po 45°. Bez šipek střílíš vodorovně před sebe. |
| Levý nebo pravý Ctrl | Švih a odraz střel |
| Levý nebo pravý Shift | Střelba raketou |
| C | Úskok se spotřebou energie |
| Escape | Pauza |

Vletující drony postupně sílí od Haiku po Opus. Fable a Mythos mají energetický štít. Rozbij ho švihem nebo odraženou střelou a zasáhni odkryté jádro. Zelené krystaly doplňují zdraví a energii. Nová zóna vytvoří checkpoint pro návrat po prohře. Po porážce Mythose dojdi k výstupní bráně na heliportu.

Pod vyvýšenými plošinkami můžeš proběhnout. Na plošinku vyskočíš z boku.

## Zdroje

- Adobe Mixamo, 3D model Aleše (asset `Remy.fbx`) a skeletální klipy. `Baseball Strike` je stažený z Mixama a zkrácený na švih raketou. Lokomoci používáme z existujících materiálů projektu. [Mixamo](https://www.mixamo.com/) · [Adobe FAQ](https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html)
- Tenisová raketa `tennis-racket/v1/lod0.glb`, tevy, CC0. [Model rakety](https://tevy.dev/models/tennis-racket)
- Zvukové efekty z balíku Sci-fi Sounds a částicové textury z Particle Pack, Kenney, CC0. [Zvuky](https://kenney.nl/assets/sci-fi-sounds) · [Částice](https://kenney.nl/assets/particle-pack)
- Three.js r180, MIT. [Vydání r180](https://github.com/mrdoob/three.js/releases/tag/r180)
- Názvy tříd dronů vycházejí z rodin modelů Claude. [Anthropic](https://www.anthropic.com/news/models)
