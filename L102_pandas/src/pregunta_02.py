from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def pregunta_02():
    """
    ¿Cuántas columnas tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        4
    """

    return pd.read_csv(DATA_DIR / "tbl0.tsv", sep="\t").shape[1]


if __name__ == "__main__":
    print(pregunta_02())
