import gzip
from collections import Counter
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "data.csv.gz"


def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """

    with gzip.open(DATA_FILE, "rt", encoding="utf-8") as file:
        months = Counter(line.split("\t")[2][5:7] for line in file)
    return sorted(months.items())


if __name__ == "__main__":
    print(pregunta_04())
