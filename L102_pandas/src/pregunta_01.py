from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def pregunta_01():
    """
    ¿Cuántos registros tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        40
    """

    return len(pd.read_csv(DATA_DIR / "tbl0.tsv", sep="\t"))


if __name__ == "__main__":
    print(pregunta_01())
