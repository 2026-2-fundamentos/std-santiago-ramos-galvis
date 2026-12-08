from pathlib import Path

import pandas as pd


def pregunta_01():
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

    activity_dir = Path(__file__).resolve().parents[1]
    data_file = activity_dir / "data" / "solicitudes_de_credito.csv.gz"
    submission_file = activity_dir / "submission" / "solicitudes_de_credito.csv"

    df = pd.read_csv(data_file, sep=";").iloc[:, 1:]

    text_columns = [
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "barrio",
        "línea_credito",
    ]
    for column in text_columns:
        df[column] = (
            df[column]
            .str.strip()
            .str.lower()
            .str.replace(r"[\s_-]+", " ", regex=True)
            .str.strip()
        )

    df["fecha_de_beneficio"] = pd.to_datetime(
        df["fecha_de_beneficio"], format="%d/%m/%Y", errors="coerce"
    ).fillna(
        pd.to_datetime(df["fecha_de_beneficio"], format="%Y/%m/%d", errors="coerce")
    )

    df["monto_del_credito"] = (
        pd.to_numeric(
            df["monto_del_credito"].astype(str).str.replace(r"[^\d.]", "", regex=True)
        )
        .round()
        .astype(int)
    )
    df["estrato"] = df["estrato"].astype(int)

    df = df.dropna(
        subset=[column for column in df.columns if column != "comuna_ciudadano"]
    )
    df = df.drop_duplicates()

    df = df[
        [
            "sexo",
            "tipo_de_emprendimiento",
            "idea_negocio",
            "barrio",
            "estrato",
            "comuna_ciudadano",
            "fecha_de_beneficio",
            "monto_del_credito",
            "línea_credito",
        ]
    ]

    submission_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(submission_file, sep=";", index=False)

    return df


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(errors="replace")
    print(pregunta_01().to_string())
