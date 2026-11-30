---
title: Die Kataloge
layout: default
parent: Gemeinsame Kataloge
pole: catalogues
nav_order: 1
permalink: /projets/catalogues/
lang: de
---

{% include retour.html %}

# Die Kataloge
{: .no_toc }

Drei Daten-Repositorys und der Editor, mit dem man dazu beitragen kann.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Auf dieser Seite</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## `reeftech-catalog`

Von mehreren Integrationen genutzt, für das Aquarium wie für das Haus:

- **equipment** — die nicht vernetzten Geräte: Bild, übliche
  Wartungsaufgaben, Verknüpfung mit einer schaltbaren Steckdose.
- **supplement** — die Dosierzusätze, damit nicht bei jedem neuen Produkt
  eine Kartenversion veröffentlicht werden muss.
- **parameter** — die Wasserwerte, chemisch und physikalisch, mit Einheit,
  Kategorie und Referenzbereich.

{% include galerie.html dossier="catalogues/reeftech" taille="petite" images="pompe-de-brassage.webp|Strömungspumpe;eclairage.webp|Beleuchtung;ecumeur.webp|Abschäumer;sterilisateur-uv.webp|UV-Klärer;chauffage.webp|Heizer;supplement-ca.webp|Kalzium;supplement-essential.webp|Spurenelemente;supplement-aragonite.webp|Aragonit" %}

## `reeftank-catalog`

Die Artensteckbriefe — Fische, Wirbellose, Pflanzen —, die die
Aquarienansicht verwendet: Name, Ansprüche, Bilder und eine aus einem
einfachen Foto erzeugte Schwimmanimation.

{% include galerie.html dossier="catalogues/reeftank" taille="petite" images="chirurgien-poudre-bleu.webp|Weißkehl-Doktorfisch;poisson-clown.webp|Clownfisch;combattant.webp|Kampffisch;apistogramma.webp|Apistogramma;etoile-de-sable.webp|Sandseestern;crevette.webp|Garnele;anubias.webp|Anubias;bucephalandra.webp|Bucephalandra;anim-poisson-clown.webp|Schwimmanimation" %}

## `house-catalog`

Was die Hausansicht zeichnet: die Bäume, die Objekte, die Teichfische, die
Beläge von Wegen und Terrassen, die Zauntypen, die Regnermodelle.

Die Einträge enthalten **nur Daten**: kein 3D-Modell, keine Textur. Ein Baum
besteht aus ein paar Zahlen und ein paar Farben je Jahreszeit; ein Objekt aus
einer Liste von Quadern, Zylindern und Kugeln. Die Karte zeichnet sie selbst,
in ihrem Stil, und ein ganzer Abschnitt wiegt wenige Kilobyte.

{% include galerie.html dossier="catalogues/house" taille="petite" images="pommier.webp|Apfelbaum, vier Jahreszeiten;cerisier-du-japon.webp|Japanische Kirsche;chene.webp|Eiche;koi.webp|Koi-Karpfen;chaise.webp|Stuhl" %}

## Der Editor

`catalog-editor` · Domain `catalog_editor` · [GitHub-Repository](https://github.com/Elwinmage/catalog-editor)

Eine Home-Assistant-Karte, um einen Eintrag hinzuzufügen oder zu korrigieren:
Man wählt den Katalog, sie schlägt die passenden Felder vor, Bild inklusive.

{% include galerie.html dossier="catalogues" taille="large" images="editeur-accueil.png|Einen Katalog wählen, einen Eintrag suchen, einen anlegen;editeur-photo.png|Ein Profilfoto vor einfarbigem Hintergrund genügt für die Animation;editeur-apercus.png|Die Animation, auf mehreren Hintergründen ausprobiert;editeur-pr.png|Dem Katalog vorschlagen und die eigenen Pull Requests verfolgen" %}

Ein gespeicherter Eintrag wird in eine lokale Schicht geschrieben, die allen
Integrationen gemeinsam ist, die den Katalog lesen: Er ist sofort nutzbar,
ohne auf eine Veröffentlichung zu warten. Ihn dem öffentlichen Katalog
vorzuschlagen — ein *Pull Request*, nach einer GitHub-Anmeldung — kommt hinzu.

## Die Projekte

{% include liste-projets.html pole="catalogues" %}
