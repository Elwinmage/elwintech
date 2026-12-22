# elwintech

Le site de documentation parapluie de mes projets Home Assistant, publié par
GitHub Pages sur <https://elwinmage.github.io/elwintech/>.

Publié en **8 langues** : français (à la racine), anglais, espagnol, allemand,
polonais, portugais, italien et néerlandais, chacune sous son préfixe
(`/en/`, `/es/`…).

## Comment c'est organisé

| Chemin | Contenu |
|---|---|
| `index.md` | La page d'accueil : les pôles, les principes communs, l'installation |
| `poles/` | Une page par pôle (aquarium, maison, eau, entretien, infrastructure, catalogues, matériel) |
| `projets/` | Une page par projet qui en mérite une |
| `en/`, `es/`, `de/`… | Les mêmes pages, traduites : même arborescence, mêmes `permalink` |
| `_data/poles.yml` | Les pôles : nom, icône, ordre, résumé, dans chaque langue |
| `_data/projets.yml` | **La source unique** : tous les projets, leurs pôles, leur état, leur résumé dans chaque langue |
| `_data/langues.yml` | Les langues publiées |
| `_data/interface.yml` | Les textes de l'interface (en-têtes de tableau, états, retour…) dans chaque langue |
| `_langues/<code>.yml` | Les réglages Jekyll propres à une langue : adresse, textes du thème, exclusions |
| `404.html` | Renvoie vers la page française quand une page n'est pas encore traduite |
| `_includes/` | Tableaux de projets, cartes de pôle, fleur, galeries, vidéos, liens de retour |
| `_sass/` | Le thème de couleurs et le CSS maison |
| `assets/drapeaux/` | Un drapeau par langue (SVG 4:3), pour le menu de langue |
| `assets/icones/` | Une vignette ronde par projet — **générée**, voir plus bas |
| `assets/images/` | Les images reprises des dépôts et les captures des cartes — **générées** |
| `scripts/check_projets.py` | Les contrôles repris par le pre-commit |
| `scripts/recup_assets.py` | Recopie icônes et images depuis les dépôts des projets |
| `scripts/captures/` | Produit les captures des cartes, avec des données de démonstration |

Le thème est [just-the-docs](https://just-the-docs.github.io/just-the-docs/),
tiré en `remote_theme` : sommaire latéral et recherche intégrée, ce que le
thème Cayman du site `reeftank` ne sait pas faire.

## Ajouter un projet

Une seule entrée dans `_data/projets.yml` :

```yaml
- slug: ha-mon-projet
  nom: Mon projet
  poles: [maison]         # un ou plusieurs ids de _data/poles.yml, le premier est le principal
  depot: ha-mon-projet    # ~ s'il n'y a pas encore de dépôt
  statut: publie          # publie | en-cours | idee
  magasin: false          # true s'il est dans le catalogue du Marketplace
  icone: ha-mon-projet.webp   # ~ sans icône ; le fichier vient de recup_assets.py
  famille: integration    # couleur du pétale : affichage | integration | infrastructure | contenu | materiel
  liens: []               # les projets avec lesquels il travaille (allumés ensemble dans la fleur)
  page: ~                 # /projets/mon-projet/ s'il a une page dédiée
  externe: ~              # documentation hébergée ailleurs
  resume:
    fr: "Une phrase, ce que ça fait."
    en: "One sentence, what it does."
    # … une ligne par langue de _data/langues.yml
```

Si le nom n'est pas un nom propre (« Pont Modbus », « Puits »), ajouter un
bloc `noms:` avec sa traduction par langue ; `etiquettes:` fait de même pour le
nom court du pétale.

Il apparaît aussitôt dans le tableau de chacun de ses pôles, et dans leur fleur
s'il a une icône. Rien à régénérer, sauf l'icône elle-même.

**Les états** disent si le projet sert, pas son numéro de version : `publie`
= utilisé tous les jours, même en 0.x ; `en-cours` = le code existe mais n'est
pas en service ; `idee` = pas encore de code publiable.

**Retirer un projet** : supprimer son entrée, puis `git rm` de sa page s'il en
avait une. Le script de contrôle refuse une page de `projets/` vers laquelle
plus aucun projet ne pointe : elle resterait dans le menu.

Pour lui donner une page : un fichier dans `projets/`, avec dans l'en-tête
`layout: default`, `parent: <titre de la page de pôle>`, `pole: <id du pôle>`
(le lien de retour s'en sert) et un `permalink` qui correspond au champ `page`.

La traduire : la même page dans `en/projets/`, `es/projets/`…, avec le même
`permalink`, `lang: <code>` et `parent: <nom du pôle dans cette langue>`. Tant
qu'une traduction manque, rien ne casse : les tableaux de cette langue pointent
vers la page française, et le script de contrôle la signale en note.

**Les images** s'écrivent `{{ site.racine }}/assets/images/…` et non avec
`relative_url` : elles sont à la racine du site et servent à toutes les
langues. Les liens entre pages, eux, restent en `relative_url` : ils restent
ainsi dans la langue de la page.

> **`layout: default` est obligatoire sur chaque page.** Jekyll n'a pas de
> gabarit par défaut : sans cette ligne, la page est publiée nue, sans menu ni
> style. `scripts/check_projets.py` le refuse.

## Icônes et images

Elles viennent des dépôts des projets et sont **recopiées** ici, pour qu'une
image renommée là-bas ne casse pas une page ici. Depuis le dossier qui contient
tous les dépôts côte à côte :

```bash
python3 elwintech/scripts/recup_assets.py
```

- **Icônes** : pour chaque projet qui déclare une `icone`, le script prend
  `<depot>/icon.png`, ou à défaut le `brand/icon.png` de l'intégration, et en
  fait une vignette ronde — la même recette que `gen_flower.py` du site
  `reeftank`.
- **Images** : la liste est la table `IMAGES` en tête du script
  (dépôt, fichier source, destination, largeur maximale).

Dans une page :

```liquid
{% include galerie.html dossier="house-view" images="a.jpg|Légende A;b.webp|Légende B" %}
{% include galerie.html taille="petite" dossier="catalogues/house" images="chene.webp|Chêne" %}
{% include fleur.html pole="aquarium" titre="ReefTech" texte="…" %}
```

## Captures des cartes

Quand un dépôt n'a pas de capture d'écran, `scripts/captures/capture.py` en
fabrique : il charge le vrai bundle de la carte dans une page vide, remplace
les quelques éléments de Home Assistant qu'elle utilise (`stubs.js`) et lui
donne un `hass` inventé (`mock-<carte>.js`). C'est la vraie carte, avec des
données de démonstration — aucune machine, aucune adresse réelle.

```bash
npm install --prefix elwintech/scripts/captures          # une fois
pip install playwright && playwright install chromium    # une fois
python3 elwintech/scripts/captures/capture.py            # toutes, ou : capture.py vpn-monitor
```

`ha-host-agent` et `ha-vpn-monitor-component` ne committent pas leur bundle :
lancer `npm ci && npm run build` dans leur dossier `card/` avant.

## Les langues

Chaque langue est un site Jekyll à part entière, construit depuis les pages de
son dossier avec les réglages de `_langues/<code>.yml` : le menu, la recherche
et les textes du thème sont donc dans la langue de la page. Les adresses sont
les mêmes d'une langue à l'autre, au préfixe près, ce qui permet au menu de
langue de mener à la même page.

Ajouter une langue :

1. Une entrée dans `_data/langues.yml`, et son drapeau dans
   `assets/drapeaux/` (une image et non un émoji : Windows n'a pas les émojis
   de drapeau et affiche deux lettres à la place).
2. `_langues/<code>.yml` : copier celui d'une autre langue et le traduire.
3. Son bloc dans `_data/interface.yml`, et sa clé dans les `noms` et les
   `resume` de `_data/poles.yml` et `_data/projets.yml`.
4. Copier `index.md`, `poles/` et `projets/` dans `<code>/`, traduire, et
   mettre `lang: <code>` dans chaque en-tête.
5. Ajouter `<code>/` aux `exclude` de `_config.yml` et de chaque
   `_langues/*.yml`, et `<code>` à la boucle de `.github/workflows/pages.yml`.

`scripts/check_projets.py` dit ce qui manque.

> **Les dossiers exclus s'écrivent avec la barre finale** (`de/`, pas `de`).
> Jekyll exclut par préfixe : `de` seul écarterait aussi le gabarit `default`,
> et tout le site sortirait sans menu ni style.

## Travailler dessus

```bash
bundle install
bundle exec jekyll serve      # le français : http://127.0.0.1:4000/elwintech/

# une autre langue, seule
bundle exec jekyll serve --config _config.yml,_langues/en.yml   # http://127.0.0.1:4000/elwintech/en/
```

En prévisualisant une langue seule, ses images n'apparaissent pas : elles sont
lues à la racine du site, que cette commande ne construit pas. Pour tout voir,
construire comme le fait le workflow — le français dans `_site`, puis chaque
langue dans `_site/<code>`.

Avant de committer :

```bash
pre-commit install            # une fois
python3 scripts/check_projets.py
```

La publication se fait par `.github/workflows/pages.yml` à chaque poussée sur
`main`. Dans les réglages du dépôt, *Pages > Source* doit être réglé sur
**GitHub Actions**.

## Le lien vers ElwinTech dans les projets

Chaque README de projet porte, sous son titre et dans sa langue, une ligne qui
renvoie ici, avec le logo House View : « Fait partie d'ElwinTech — … » pour un
projet hors ReefTech, et une seconde ligne sous « Fait partie de l'écosystème
ReefTech » pour un projet ReefTech. Un script l'écrit dans les dépôts de
`_data/projets.yml`, rangés à côté de celui-ci :

```bash
python3 scripts/reference_projets.py           # écrit la ligne dans tous les README
python3 scripts/reference_projets.py --check   # dit lesquels ne sont plus à jour
```

Pour changer la phrase ou le logo, modifier le script et le relancer ; un
nouveau projet reçoit sa ligne de la même façon. Quatre dépôts ReefTech
génèrent leurs README (`scripts/gen_readme.py` de ha-reeftank-component,
ha-reef-maintenance-component et ha-reef-blueprints, `scripts/make_readme.py`
de reeftank-catalog) et portent une copie de la phrase : la changer là aussi,
`--check` signale l'écart.

## Rapport avec le site `reeftank`

Le pôle aquarium renvoie pour l'instant vers le site `reeftank`, qui garde ses
tableaux de compatibilité appareil par appareil et ses modèles 3D. Sa reprise
ici, avec redirection des anciennes adresses, viendra dans un second temps.
