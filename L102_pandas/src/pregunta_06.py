from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def pregunta_06():
    """
    Usando `data/tbl1.tsv`, obtenga los valores distintos de la columna `c4`,
    conviértalos a mayúsculas y retórnelos como una lista ordenada
    alfabéticamente.

    Ejemplo del formato de la respuesta:

        ["A", "B", "C", "D", "E", "F", "G"]
    """

    return sorted(
        pd.read_csv(DATA_DIR / "tbl1.tsv", sep="\t")["c4"].str.upper().unique()
    )


if __name__ == "__main__":
    print(pregunta_06())
