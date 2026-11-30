---
title: Host Agent
layout: default
parent: Infrastruktura
pole: infrastructure
nav_order: 1
permalink: /projets/host-agent/
lang: pl
---

{% include retour.html %}

# Host Agent
{: .no_toc }

Stan serwerów Linux i ich kopii zapasowych, w Home Assistant.
{: .fs-5 .fw-300 }

`ha-host-agent` · domena `host_agent` · [repozytorium GitHub](https://github.com/Elwinmage/ha-host-agent)

<img class="et-capture" src="{{ site.racine }}/assets/images/captures/host-agent.png" alt="Karta Host Agent: dyski, systemy plików, kopie zapasowe i stan serwera" width="560">

Prawdziwa karta, dane demonstracyjne.
{: .et-note-capture }

## Cztery elementy

- **Agent** w Pythonie na każdej maszynie, który publikuje to, co widzi, przez
  MQTT.
- **Integracja**, która dodaje maszynę na podstawie jej adresu i dostępu SSH,
  instaluje na niej agenta, konfiguruje go i aktualizuje — z automatycznym
  wycofaniem, jeśli nowa wersja się nie zgłosi.
- Dedykowana **karta**, dostarczana przez integrację.
- **Blueprint** alertów dla każdego problemu zgłoszonego przez agenta.

## Co jest zgłaszane

| Obszar | Co jest nadzorowane |
|:---|:---|
| Dyski | Stan SMART, temperatury, zaplanowane autotesty |
| Systemy plików | Oczekiwane punkty montowania, miejsce, i-węzły, przejście w tryb tylko do odczytu |
| Kopie zapasowe | Skarbce dirvish, wiek ostatniej udanej, spójność |
| Zadania | Świeżość pliku lub raportu przesłanego przez skrypt (rsync, cron…) |
| System | Temperatura, pamięć, zegar, zasilanie Raspberry Pi |
| Pamięć masowa | RAID i ZFS: pojemność, wiek ostatniego *scrub* |
| Usługi | Jednostki systemd, które mają działać, oczekujące aktualizacje |
| Jądro | Błędy z dziennika, z regułami wykluczeń tworzonymi z poziomu karty |
| Karty graficzne | Temperatura i pamięć wideo, NVIDIA i AMD |

Kopia zapasowa, która po cichu się nie udaje, to awaria, którą odkrywa się za
późno: to przede wszystkim dla niej istnieje ten projekt.

## Co Home Assistant może zrobić na maszynie

Celowo niewiele. Dane logowania SSH służą tylko do instalacji i nie są
przechowywane. Potem Home Assistant dysponuje jedynie ograniczonym kontem,
uprawnionym do uruchomienia jednego polecenia, które sprawdza każdy argument:
może zainstalować, zrestartować lub usunąć agenta, ale nie ma ani powłoki, ani
prawa zapisu do kopii zapasowych.
