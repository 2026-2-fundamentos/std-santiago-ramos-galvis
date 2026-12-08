import re
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "clusters_report.txt"

CLUSTER_RE = re.compile(r"^\s+(\d+)\s+(\d+)\s+([\d,]+)\s*%\s+(.*)$")


def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """

    with open(DATA_FILE, encoding="utf-8") as file:
        lines = file.readlines()

    start = next(i for i, line in enumerate(lines) if line.startswith("---")) + 1

    rows = []
    for line in lines[start:]:
        match = CLUSTER_RE.match(line)
        if match:
            cluster, cantidad, porcentaje, palabras = match.groups()
            rows.append([int(cluster), int(cantidad), porcentaje, [palabras]])
        elif line.strip() and rows:
            rows[-1][3].append(line)

    return pd.DataFrame(
        [
            (
                cluster,
                cantidad,
                float(porcentaje.replace(",", ".")),
                ", ".join(
                    keyword.strip()
                    for keyword in (
                        " ".join(" ".join(words).split()).rstrip(".").split(",")
                    )
                ),
            )
            for cluster, cantidad, porcentaje, words in rows
        ],
        columns=[
            "cluster",
            "cantidad_de_palabras_clave",
            "porcentaje_de_palabras_clave",
            "principales_palabras_clave",
        ],
    )


if __name__ == "__main__":
    print(pregunta_01().to_string())
