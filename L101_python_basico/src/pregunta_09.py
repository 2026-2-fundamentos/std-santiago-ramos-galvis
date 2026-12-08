import gzip
from collections import Counter
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """

    counts = Counter()
    with gzip.open(DATA_FILE, "rt", encoding="utf-8") as file:
        for line in file:
            metrics = line.rsplit("\t", 1)[1].strip()
            counts.update(pair.split(":")[0] for pair in metrics.split(","))
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print(pregunta_09())
