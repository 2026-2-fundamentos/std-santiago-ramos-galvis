import gzip
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def pregunta_01():
    """
    Calcule la suma de los valores de la segunda columna (`value`) del
    archivo `data/data.csv.gz` y retorne el resultado como un número entero.

    Ejemplo del formato de la respuesta:

        214
    """

    with gzip.open(DATA_FILE, "rt", encoding="utf-8") as file:
        return sum(int(line.split("\t")[1]) for line in file)

if __name__ == "__main__":
    print(pregunta_01())
