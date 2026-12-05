# ARCANA III — instrukcja po polsku

Projekt łączy trzy **niezależne** modele: syntetyczną sieć neuronalną z umownym indeksem nagrody, więzi i bezpieczeństwa; dokładną ewolucję kwantową łańcucha spinów; klasyczną mapę oscylatorów z dwukrotną symetrią. Nie jest modelem realnej magii, nieba, świadomości po śmierci ani dowodem, że miłość ma naturę kryształu czasowego.

1. Rozpakuj ZIP.
2. W terminalu przejdź do katalogu projektu. `python -m pip install -e ".[test]"`.
3. `arcana --quick --out quick-results` — szybki przebieg.
4. `arcana --seed 42 --out results` — pełny przebieg, odtwarza dane.
5. Otwórz `results/index.html` (gotowy dashboard jest już w paczce).
6. `python -m pytest -q` — testy.

Własna macierz: `arcana --matrix examples/connectome.csv --out custom-results`. Kolejność obszarów opisana w METHODS.md. Format CSV bez nagłówków. Dane wejściowe nie muszą odpowiadać rzeczywistemu konektomowi.

## Najciekawsze wyniki

- Dla N=8, J=1.2 i błędu impulsu 8%, lokalny parametr Q2 wynosi 0.817, globalny 0.268, a lokalny w kontroli J=0 tylko 0.077. Silny lokalny porządek może być ukryty przez uśrednianie.
- Efekt zaprojektowanego bodźca więzi: 0.126 przy pełnej sieci i 0.073 po wyzerowaniu sprzężenia. Różnica 0.053 pokazuje wpływ rekurencji w modelu, ale nie jest odkryciem neurobiologicznym.
- W modelu klasycznym samo dwukrotne przypięcie fazy daje Q2 około 0.999. Samo podwojenie okresu nie dowodzi istnienia kwantowego kryształu czasowego.

Repozytorium i opis publikacyjny są po angielsku, aby ułatwić międzynarodową współpracę. Szczegóły uruchomienia GitHub Pages w PUBLISH.md. Przed publikacją wybierz nazwę repozytorium i uzupełnij autorstwo/licencję. Nie sugeruj w opisie, że wykazano fizyczny związek miłości z kryształami czasowymi.
