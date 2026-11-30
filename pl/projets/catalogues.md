---
title: Katalogi
layout: default
parent: Wspólne katalogi
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: pl
---

{% include retour.html %}

# Katalogi
{: .no_toc }

Trzy repozytoria danych i edytor, który pozwala je uzupełniać.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Na tej stronie</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Używany przez kilka integracji, zarówno akwarium, jak i domu:

- **equipment** — sprzęt bez łączności: obraz, typowe zadania konserwacyjne,
  powiązanie ze sterowanym gniazdkiem.
- **supplement** — suplementy do dozowania, aby nie trzeba było wydawać
  wersji karty przy każdym nowym produkcie.
- **parameter** — parametry wody, chemiczne i fizyczne, z jednostką,
  kategorią i zakresem odniesienia.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Pompa cyrkulacyjna;eclairage.webp|Oświetlenie;ecumeur.webp|Odpieniacz;sterilisateur-uv.webp|Sterylizator UV;chauffage.webp|Grzałka;supplement-ca.webp|Wapń;supplement-essential.webp|Mikroelementy;supplement-aragonite.webp|Aragonit" %}

## `reeftank-catalog`

Karty gatunków — ryby, bezkręgowce, rośliny — używane przez widok akwarium:
nazwa, wymagania, obrazy i animacja pływania zbudowana ze zwykłego zdjęcia.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Pokolec niebieski;poisson-clown.webp|Błazenek;combattant.webp|Bojownik;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Rozgwiazda piaskowa;crevette.webp|Krewetka;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Animacja pływania" %}

## `house-catalog`

To, co rysuje widok domu: drzewa, obiekty, ryby stawowe, nawierzchnie ścieżek
i tarasów, typy ogrodzeń, modele zraszaczy.

Karty zawierają **wyłącznie dane**: ani modelu 3D, ani tekstury. Drzewo to
kilka liczb i kilka kolorów na porę roku; obiekt to lista prostopadłościanów,
walców i kul. Karta rysuje je sama, w swoim stylu, a cała sekcja waży kilka
kilobajtów.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Jabłoń, cztery pory roku;cerisier-du-japon.webp|Wiśnia japońska;chene.webp|Dąb;koi.webp|Karpie koi;chaise.webp|Krzesło" %}

## Edytor

`catalog-editor` · domena `catalog_editor` · [repozytorium GitHub](https://github.com/Elwinmage/catalog-editor)

Karta Home Assistant do dodawania lub poprawiania wpisu: wybiera się katalog,
a ona proponuje odpowiednie pola, łącznie z obrazem.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Wybrać katalog, wyszukać wpis, utworzyć nowy;editeur-photo.png|Do animacji wystarczy zdjęcie z profilu na jednolitym tle;editeur-apercus.png|Animacja wypróbowana na kilku tłach;editeur-pr.png|Zaproponować katalogowi i śledzić swoje pull requesty" %}

Zapisany wpis trafia do warstwy lokalnej, wspólnej dla wszystkich integracji
czytających katalog: służy od razu, bez czekania na publikację.
Zaproponowanie go publicznemu katalogowi — *pull request*, po uwierzytelnieniu
w GitHubie — jest dodatkiem.

## Projekty

{% include liste-projets.html pole="catalogues" %}
