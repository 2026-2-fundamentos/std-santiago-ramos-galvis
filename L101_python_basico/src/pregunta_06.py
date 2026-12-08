import gzip
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """

    stats = {}
    with gzip.open(DATA_FILE, "rt", encoding="utf-8") as file:
        for line in file:
            metrics = line.rsplit("\t", 1)[1].strip()
            for pair in metrics.split(","):
                key, value = pair.split(":")
                value = int(value)
                low, high = stats.get(key, (value, value))
                stats[key] = (min(low, value), max(high, value))
    return [(key, low, high) for key, (low, high) in sorted(stats.items())]


if __name__ == "__main__":
    print(pregunta_06())
