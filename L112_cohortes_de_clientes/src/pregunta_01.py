from pathlib import Path

import pandas as pd


def build_cohort_analysis() -> pd.DataFrame:
    """
    Una tienda quiere saber si sus clientes vuelven a comprar después de su
    primera compra. Para responder, agrupe a los clientes en cohortes según
    el mes de su primera compra y mida, mes a mes, qué proporción de cada
    cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
    orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

    Use estas definiciones:

    - `cohort_month`: el mes de la primera compra del cliente, escrito como
      `AAAA-MM`.
    - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
      mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
    - `active_customers`: la cantidad de clientes distintos de la cohorte que
      compraron en ese período.
    - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
      clientes activos en el período 0.
    - `retention_rate`: `active_customers` sobre `cohort_size`.

    Genere dos archivos en `submission/`:

    1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
       `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
       `retention_rate`, y una fila por cada combinación cohorte–período
       observada, ordenadas por cohorte y período.

    2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
       con una fila por cohorte (eje vertical) y una columna por período
       (eje horizontal). Muestre los valores como porcentajes. Los períodos
       que todavía no se pueden observar para una cohorte no significan
       retención cero: déjelos vacíos en el mapa.

    La función también debe retornar la tabla de retención.

    Ejemplo del formato de `cohort_retention.csv`:

        cohort_month,period_index,active_customers,cohort_size,retention_rate
        2022-01,0,100,100,1.0
        2022-01,1,26,100,0.26
        ...
    """

    base = Path(__file__).resolve().parents[1]
    submission = base / "submission"
    submission.mkdir(exist_ok=True)

    orders = pd.read_csv(base / "data" / "sales.csv.gz", parse_dates=["OrderDate"])
    orders["order_month"] = orders["OrderDate"].dt.to_period("M")
    orders["cohort_month"] = orders.groupby("CustomerID")["order_month"].transform(
        "min"
    )
    orders["period_index"] = (
        (orders["order_month"].dt.year - orders["cohort_month"].dt.year) * 12
        + orders["order_month"].dt.month
        - orders["cohort_month"].dt.month
    )

    active = (
        orders.drop_duplicates(["CustomerID", "cohort_month", "period_index"])
        .groupby(["cohort_month", "period_index"])
        .size()
        .rename("active_customers")
        .reset_index()
    )
    cohort_size = active[active["period_index"] == 0].set_index("cohort_month")[
        "active_customers"
    ]
    active["cohort_size"] = active["cohort_month"].map(cohort_size)
    active["retention_rate"] = active["active_customers"] / active["cohort_size"]
    active["cohort_month"] = active["cohort_month"].astype(str)
    table = active.sort_values(["cohort_month", "period_index"]).reset_index(drop=True)

    table.to_csv(submission / "cohort_retention.csv", index=False)
    _plot_heatmap(table, submission / "cohort_retention_heatmap.png")

    return table


def _plot_heatmap(table: pd.DataFrame, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    pivot = table.pivot(
        index="cohort_month", columns="period_index", values="retention_rate"
    ).reindex(columns=range(table["period_index"].max() + 1))

    fig, ax = plt.subplots(figsize=(10, 6))
    cmap = plt.get_cmap("YlGnBu").copy()
    cmap.set_bad("white")
    image = ax.imshow(
        np.ma.masked_invalid(pivot.to_numpy(dtype=float)),
        cmap=cmap,
        vmin=0,
        vmax=1,
        aspect="auto",
    )
    ax.set_xticks(range(pivot.shape[1]))
    ax.set_xticklabels(pivot.columns)
    ax.set_yticks(range(pivot.shape[0]))
    ax.set_yticklabels(pivot.index)
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte (mes de primera compra)")
    ax.set_title("Retención de clientes por cohorte")

    for row in range(pivot.shape[0]):
        for col in range(pivot.shape[1]):
            value = pivot.iat[row, col]
            if pd.notna(value):
                ax.text(col, row, f"{value:.0%}", ha="center", va="center")

    fig.colorbar(image, ax=ax, label="Retención")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    print(build_cohort_analysis().to_string(index=False))
