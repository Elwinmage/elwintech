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
| `_data/projets.yml` | **La source unique** : tous les projets, leur pôle, leur état, leur résumé |
| `_data/langues.yml` | Les langues publiées |
| `_includes/` | Le rendu des tableaux de projets, des cartes de pôle, des pastilles d'état |
| `_sass/` | Le thème de couleurs et le peu de CSS maison |
| `scripts/check_projets.py` | Les contrôles repris par le pre-commit et la CI |

Le thème est [just-the-docs](https://just-the-docs.github.io/just-the-docs/),
tiré en `remote_theme` : sommaire latéral et recherche intégrée, ce que le
thème Cayman du site `reeftank` ne sait pas faire.

## Ajouter un projet

Une seule entrée dans `_data/projets.yml` :

```yaml
- slug: ha-mon-projet
  nom: Mon projet
  pole: maison            # un id de _data/poles.yml
  depot: ha-mon-projet    # ~ s'il n'y a pas encore de dépôt
  statut: en-cours        # publie | en-cours | idee
  magasin: false          # true s'il est dans le catalogue du Marketplace
  page: ~                 # /projets/mon-projet/ s'il a une page dédiée
  externe: ~              # documentation hébergée ailleurs
  resume:
    fr: "Une phrase, ce que ça fait."
```

Il apparaît aussitôt dans le tableau de son pôle. Rien à régénérer.

Pour lui donner une page : un fichier dans `projets/`, avec
`parent: <titre de la page de pôle>` et un `permalink` qui correspond au champ
`page`. `scripts/check_projets.py` refuse une référence qui ne mène nulle part.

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
