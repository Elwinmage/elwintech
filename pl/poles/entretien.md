---
title: Konserwacja
layout: default
nav_order: 40
has_children: true
permalink: /poles/entretien/
lang: pl
---

{% include retour.html %}

# Konserwacja
{: .no_toc }

Powtarzające się zadania w domu: filtry klimatyzacji, przegląd kotła, wkłady,
uszczelki, spuszczanie wody.
{: .fs-5 .fw-300 }

Home Assistant bardzo dobrze potrafi powiedzieć, co urządzenie robi w tej
chwili. Nie potrafi powiedzieć, że filtr ma za sobą 400 godzin i powinien
zostać wymieniony trzy tygodnie temu. Tym właśnie zajmuje się ten dział,
przejęty z konserwacji akwarium i rozszerzony na resztę domu: hierarchia
*miejsce > urządzenie > zadanie*, częstotliwości, które mogą być sezonowe, i
przypomnienie, gdy termin mija.

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/maintenance-hub.png" alt="Karta Maintenance Hub: zadania pogrupowane według urządzenia, z terminem" width="560">

Prawdziwa karta, dane demonstracyjne.
{: .et-note-capture }

## Projekty

{% include liste-projets.html pole="entretien" %}
