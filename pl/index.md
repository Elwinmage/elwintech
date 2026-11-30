---
title: Strona główna
layout: default
nav_order: 1
permalink: /
lang: pl
---

{% include selecteur-langue.html %}

# ElwinTech
{: .no_toc }

Zestaw projektów open source, dzięki którym cały dom mieści się w Home
Assistant: budynek, woda, akwarium, konserwacja i maszyny, które utrzymują
resztę przy życiu. Każdy projekt instaluje się osobno; zostały pomyślane tak,
by działać razem.
{: .fs-5 .fw-300 }

<img class="et-vitrine" src="{{ site.racine }}/assets/images/house-view/vitrine.jpg" alt="Dom i jego działka w widoku 3D w Home Assistant">

[Przeglądaj działy](#les-poles){: .btn .btn-primary .mr-2 }
[Zobacz na GitHubie](https://github.com/Elwinmage){: .btn }

---

## Działy
{: #les-poles }

{% include cartes-poles.html %}

**ReefTech** to najstarszy z tych działów i najlepiej udokumentowany: to z
niego pochodzą klocki używane wszędzie indziej. Jego szczegółowa dokumentacja
nadal znajduje się na [stronie ReefTech](https://elwinmage.github.io/reeftank/pl.html).

---

## Co łączy wszystkie projekty

### Najpierw lokalnie

Urządzenie, które mówi lokalnie, jest sterowane lokalnie. Gdy producent nie
zostawia wyboru, używana jest jego chmura i jest to jasno powiedziane; gdy
jego oprogramowanie da się wymienić, jest wymieniane.

### Mechanizm po jednej stronie, zasady po drugiej

Integracja zawiera logikę i emituje zdarzenia. Blueprint decyduje, kto zostaje
powiadomiony, kiedy i o której godzinie lepiej milczeć. Nic nie jest
powiadamiane regułami wpisanymi na sztywno w kod: nawyków każdego z nas nie
trzeba kompilować od nowa.

### Dane poza kodem

Sprzęt, gatunki, drzewa, modele zraszaczy: wszystko to żyje we
[wspólnych katalogach]({{ '/poles/catalogues/' | relative_url }}), które
integracje pobierają. Dodanie urządzenia nie wymaga nowej wersji karty.

### Karty nie wychodzą do Internetu

Karty Lovelace nie wykonują żadnego wychodzącego wywołania sieciowego:
wszystko, co pokazują, dostarcza im integracja. Pulpit da się wyświetlić także
bez dostępu do Internetu.

---

## Instalacja

Od wersji Home Assistant 2026.11 HACS jest częścią Home Assistant pod nazwą
**Marketplace** (*Ustawienia > Marketplace*). W starszym Home Assistant te
same kroki działają w HACS.

Projekty oznaczone w tabelach jako *Marketplace* są w katalogu domyślnym:
instaluje się je zwykłym wyszukiwaniem. Pozostałe dodaje się jako
repozytorium niestandardowe, z adresem GitHub podanym na ich stronie.

---

## Stany projektów

| Oznaczenie | Co to znaczy |
|:---|:---|
| ✅ opublikowany | Używany u mnie codziennie i wersjonowany, niezależnie od numeru wersji |
| 🚧 w rozwoju | Kod istnieje, ale nie jest jeszcze w użyciu |
| 💡 w analizie | Potrzeba jest określona, nie ma jeszcze kodu do opublikowania |

Ta legenda dotyczy **projektów**. Wewnątrz każdego projektu zgodność
**urządzeń** opisuje druga legenda, ta z repozytoriów: ✅ obsługiwane,
🚧 w toku, 🧪 nietestowane, ❌ jeszcze nieobsługiwane.

---

## Kontakt

Problem, pomysł, urządzenie do rozpoznania: otwórz *issue* w odpowiednim
repozytorium. Odnośnik znajduje się na stronie projektu.
