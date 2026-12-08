import gzip
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """

    stats = {}
    with gzip.open(DATA_FILE, "rt", encoding="utf-8") as file:
        for line in file:
            letter, value = line.split("\t")[:2]
            value = int(value)
            high, low = stats.get(letter, (value, value))
            stats[letter] = (max(high, value), min(low, value))
    return [(letter, high, low) for letter, (high, low) in sorted(stats.items())]


if __name__ == "__main__":
    print(pregunta_05())
