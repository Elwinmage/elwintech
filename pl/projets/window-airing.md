---
title: Window Airing
layout: default
parent: Dom
pole: maison
nav_order: 2
permalink: /projets/window-airing/
lang: pl
---

{% include retour.html %}

# Window Airing
{: .no_toc }

Pilnuje wietrzenia pomieszczenie po pomieszczeniu i ostrzega, gdy idzie źle.
{: .fs-5 .fw-300 }

`ha-window-airing` · domena `window_airing` · [repozytorium GitHub](https://github.com/Elwinmage/ha-window-airing)

## Co robi

Jeden wpis konfiguracji na pomieszczenie. Integracja sama odkrywa w nim
kontaktrony okien, czujniki temperatury i klimatyzator obszaru, a potem śledzi
trwające wietrzenie: różnicę między wnętrzem a zewnętrzem, trend temperatury,
pamięć stanu okna między restartami, wyłączanie i wznawianie klimatyzacji,
dopóki okno jest otwarte.

Udostępnia encje — różnicę, średnią wewnętrzną i trzy czujniki binarne:
*wietrzenie ma sens*, *otwarte w deszczu*, *temperatura rośnie* — oraz emituje
zdarzenia `window_airing_alert` typu *airing*, *rain* lub *season*. Na tym
kończy.

## Powiadomienie jest obok

O reszcie decyduje blueprint dostarczany z komponentem: jaki cel `notify` i w
jakich godzinach lepiej milczeć. Zmiana zasad powiadamiania nie wymaga
dotykania integracji.

## Lato, zima

| | Lato | Zima |
|:---|:---|:---|
| Alert zamknięcia | Różnica temperatur i trend | Sam czas otwarcia, dla każdego okna |
| Przypomnienia | Brak | Co 10 min, najwyżej 3 |
| Wyłączane klimatyzatory | Wszystkie, które pracują | Te, które potrafią chłodzić |
| Godziny ciszy | Przestrzegane | Ignorowane |

Tryb zimowy pochodzi z opcjonalnego wpisu „Dom”, wspólnego dla wszystkich
pomieszczeń. Przejście z jednej pory roku do drugiej może być automatyczne: na
zimę, gdy ogrzewanie pracowało w ciągu dnia wystarczająco długo, na lato po
kilku dniach bez grzania.

## Bez czujnika zewnętrznego

Mieszkanie bez zewnętrznego czujnika temperatury używa encji `weather`
— na przykład Met.no — jako źródła zewnętrznego.

## Które okno?

Alert dotyczy pomieszczenia, ale zamknąć trzeba okno. Oprócz zdarzenia, które
znika po wyemitowaniu, integracja przechowuje listę okien, których to dotyczy,
jako **stan**: latem wszystkie otwarte, zimą tylko te, które przekroczyły swój
czas. Karta może więc pokazać właściwe okno, nawet po przeładowaniu strony.

## W widoku domu

[House View]({{ '/projets/house-view/' | relative_url }}) czyta tę listę: okno
do zamknięcia miga na czerwono, pod piktogramem otwartego okna — chmurą
deszczową dla okna otwartego w deszczu. Kliknięcie piktogramu otwiera czujnik
pomieszczenia, z jego powodami i temperaturami.

<img class="et-capture" src="{{ site.racine }}/assets/images/house-view/anim-aeration.webp" alt="W widoku 3D domu okno, które pozostało otwarte, miga na czerwono pod piktogramem" width="440">

Te alerty nie są liczone razem z alarmami domu: okno do zamknięcia to ani
wyciek, ani dym.
