# Roadmapa app-ml-lab

**Plan 1.0.0 | 2026-12-03.** Cel: odtwarzalne uruchamianie pojedynczych eksperymentów przez Python CLI, lokalnie lub na zatwierdzonym hoście SSH. Pierwsza ścieżka badawcza ma obsłużyć jeden mały, deterministyczny eksperyment bez zależności od konkretnego algorytmu.

## Stan i granice

[src/ml_lab.py](src/ml_lab.py) już rozróżnia podgląd konfiguracji i jawne `--execute`, przekazuje kod wyjścia i obsługuje opcjonalne SSH. [Testy](tests/test_ml_lab.py) symulują SSH; nie potwierdzają zdalnego hosta ani Androida. [Stan projektu](PROJECT_STATE.yaml), [architektura](ARCHITECTURE.md) i [runbook](docs/runbook.md) nadal opisują scaffold; ich uzgodnienie z CLI ma pierwszeństwo przed rozbudową. Kontrakt przykładowego zdarzenia z szablonu nie jest formatem wyników ML Lab.

Repozytorium posiada uruchamianie procesu i jego wynik, nie algorytmy, dane ani wnioski naukowe. Brak przypiętego odbiorcy MSC lub LIB w [metadanych](config/component.json). Pilot w projekcie ARC/MSC jest proponowany. Dopiero drugi rzeczywisty przypadek użycia może uzasadnić wspólny kontrakt albo zależność LIB. GUI, kolejka i scheduler są poza zakresem.

Pozostaw kryterium otwarte, dopóki dowód na dokładnym SHA nie jest dostępny. Zadania zapisuj w GitHub Issues, a wydania w Milestones. SemVer nie jest miarą dojrzałości.

## M0 Koncepcja

- [ ] M0.1 Wybrać jeden eksperyment pilotażowy i wskazać repozytorium źródła, konfiguracji i wyników.
- [ ] M0.2 Uzgodnić minimalny scenariusz: podgląd bez skutków, jawny start, zapis wyniku i poprawny kod wyjścia.

## M1 Kontrakt wejścia i wyniku

- [ ] M1.1 Opisać `command`, `cwd` i opcjonalne `host`, granice zaufania oraz błędy wejścia.
- [ ] M1.2 Uzgodnić minimalny zapis konfiguracji bez sekretów, SHA kodu, środowiska, wersji danych i rezultatu.

## M2 Powtarzalny przebieg lokalny

- [ ] M2.1 Odtworzyć ten sam scenariusz na syntetycznych danych w czystym środowisku Python 3.11+.
- [ ] M2.2 Wykazać, że podgląd nie uruchamia procesu, a błędna konfiguracja nie daje wyniku pozornego sukcesu.

## M3 Uruchomienie SSH

- [ ] M3.1 Na odizolowanym, zatwierdzonym hoście SSH potwierdzić katalog roboczy, przekazywanie argumentów i kod wyjścia.
- [ ] M3.2 Rozróżnić błąd transportu i błąd eksperymentu oraz udokumentować ręczne wznowienie bez podwójnego uruchomienia.

## M4 Pilot badawczy

- [ ] M4.1 Powtórzyć referencyjny przebieg po przypięciu SHA i konfiguracji oraz porównać wyniki według jawnej tolerancji.
- [ ] M4.2 Zweryfikować granice logów i artefaktów; platformę bez odtworzonego scenariusza oznaczyć jako niezweryfikowaną.

## M5 Obsługa

- [ ] M5.1 Uzgodnić README, ARCHITECTURE, PROJECT_STATE i runbook z istniejącym CLI oraz potwierdzonym zakresem.
- [ ] M5.2 Zlecić drugiej osobie uruchomienie przykładu z instrukcji i odczyt kodu oraz wyniku awarii.

## M6 Stabilizacja

- [ ] M6.1 Zweryfikować kompatybilność konfiguracji i zachowanie na wszystkich jawnie wspieranych platformach.
- [ ] M6.2 Sprawdzić prawa, prywatny kanał bezpieczeństwa, ochronę main i dowody wydania.

## M7 Pierwsze stabilne wydanie

- [ ] M7.1 Po przeglądzie i zgodzie opublikować identyfikowalny artefakt z SHA.
- [ ] M7.2 Uruchomić przypięty artefakt w scenariuszu odbiorcy; repozytorium pilota zachowuje własny stan reprodukcyjny.
