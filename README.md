# elwintech

Le site de documentation parapluie de mes projets Home Assistant, publié par
GitHub Pages sur <https://elwinmage.github.io/elwintech/>.

Pour l'instant **en français seulement** ; l'arborescence est prête pour les
autres langues.

## Comment c'est organisé

| Chemin | Contenu |
|---|---|
| `index.md` | La page d'accueil : les pôles, les principes communs, l'installation |
| `poles/` | Une page par pôle (aquarium, maison, eau, entretien, infrastructure, catalogues, matériel) |
| `projets/` | Une page par projet qui en mérite une |
| `_data/poles.yml` | Les pôles : nom, icône, ordre, résumé |
| `_data/projets.yml` | **La source unique** : tous les projets, leurs pôles, leur état, leur résumé |
| `_data/langues.yml` | Les langues publiées |
| `_includes/` | Tableaux de projets, cartes de pôle, fleur, galeries, liens de retour |
| `_sass/` | Le thème de couleurs et le CSS maison |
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
```

Il apparaît aussitôt dans le tableau de chacun de ses pôles, et dans leur fleur
s'il a une icône. Rien à régénérer, sauf l'icône elle-même.

**Les états** disent si le projet sert, pas son numéro de version : `publie`
= utilisé tous les jours, même en 0.x ; `en-cours` = le code existe mais n'est
pas en service ; `idee` = pas encore de code publiable.

**Retirer un projet** : supprimer son entrée, puis `git rm` de sa page s'il en
avait une. Le script de contrôle refuse une page de `projets/` vers laquelle
plus aucun projet ne pointe : elle resterait dans le menu.

Pour lui donner une page : un fichier dans `projets/`, avec dans l'en-tête
`layout: default`, `parent: <titre de la page de pôle>` et un `permalink` qui
correspond au champ `page`.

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

## Ajouter une langue

1. Une entrée dans `_data/langues.yml`, par exemple
   `{ code: en, nom: English, drapeau: "🇬🇧", prefixe: /en }`.
2. Copier `index.md`, `poles/` et `projets/` dans `en/`, traduire, et mettre
   `lang: en` dans chaque en-tête.
3. Remplir la clé `en` des `resume` de `_data/projets.yml` et de
   `_data/poles.yml` — le script de contrôle le réclame pour chaque langue
   déclarée.

Le sélecteur de langue apparaît tout seul dès qu'il y a plus d'une entrée.

## Travailler dessus

```bash
bundle install
bundle exec jekyll serve      # http://127.0.0.1:4000/elwintech/
```

Avant de committer :

```bash
pre-commit install            # une fois
python3 scripts/check_projets.py
```

La publication se fait par `.github/workflows/pages.yml` à chaque poussée sur
`main`. Dans les réglages du dépôt, *Pages > Source* doit être réglé sur
**GitHub Actions**.

## Rapport avec le site `reeftank`

Le pôle aquarium renvoie pour l'instant vers le site `reeftank`, qui garde ses
tableaux de compatibilité appareil par appareil et ses modèles 3D. Sa reprise
ici, avec redirection des anciennes adresses, viendra dans un second temps.
