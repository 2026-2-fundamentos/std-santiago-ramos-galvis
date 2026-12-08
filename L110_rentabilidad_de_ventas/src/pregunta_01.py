from pathlib import Path

import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Una cadena de suministros de oficina vende mucho, pero la gerencia
    sospecha que parte de esas ventas no deja utilidad. El archivo
    `data/superstore_orders.csv.gz` tiene una fila por línea de pedido, con
    el número de pedido (`Order ID`), las ventas (`Sales`), la utilidad
    (`Profit`), el descuento aplicado (`Discount`, como proporción), el
    segmento del cliente (`Customer Segment`) y la categoría del producto
    (`Product Category`). Una utilidad negativa significa que la línea se
    vendió con pérdida.

    Use estas definiciones:

    - Margen (`profit_margin`): utilidad sobre ventas.
    - Línea con pérdida: una línea cuya utilidad es negativa.
    - `loss_line_rate`: la proporción de líneas con pérdida.
    - `lost_profit`: la suma de las pérdidas de las líneas con pérdida,
      escrita como número positivo.
    - Rango de descuento (`discount_band`): `0%` si no hubo descuento,
      `1%-5%` si fue mayor que 0 y hasta 5 %, `6%-10%` si fue mayor que 5 % y
      hasta 10 %, y `más de 10%` en otro caso.

    Genere tres archivos en `submission/`, sin el índice de Pandas y con las
    columnas en el orden indicado:

    1. `profitability_summary.csv`, con una sola fila: `lines` (cantidad de
       líneas), `orders` (pedidos distintos), `sales`, `profit`,
       `profit_margin`, `loss_lines` (cantidad de líneas con pérdida),
       `loss_line_rate` y `lost_profit`.

    2. `discount_summary.csv`, con una fila por rango de descuento, en el
       orden en que se definieron arriba: `discount_band`, `lines`, `sales`,
       `profit`, `profit_margin`, `loss_line_rate` y `lost_profit`.

    3. `priority_segments.csv`, con los cinco segmentos segmento–categoría
       que más utilidad pierden: `Customer Segment`, `Product Category`,
       `lines`, `sales`, `profit`, `profit_margin` y `lost_profit`. Considere
       solamente segmentos con al menos 100 líneas y ordénelos por
       `lost_profit` de mayor a menor.

    La función también debe retornar las tres tablas, en el mismo orden.

    Ejemplo del formato de `discount_summary.csv`:

        discount_band,lines,sales,profit,profit_margin,loss_line_rate,...
        0%,166,170539.05,29472.3789,0.1728,0.488,...
        ...
    """

    data_path = (
        Path(__file__).resolve().parents[1] / "data" / "superstore_orders.csv.gz"
    )
    df = pd.read_csv(
        data_path,
        sep=";",
        encoding="utf-8-sig",
        decimal=",",
    )

    df["discount_band"] = pd.cut(
        df["Discount"],
        bins=[-0.001, 0.0, 0.05, 0.10, float("inf")],
        labels=["0%", "1%-5%", "6%-10%", "más de 10%"],
    )
    df["loss_profit"] = df["Profit"].where(df["Profit"] < 0, 0.0).abs()

    def summarize(group: pd.DataFrame) -> pd.Series:
        sales = group["Sales"].sum()
        profit = group["Profit"].sum()
        loss_lines = int((group["Profit"] < 0).sum())
        return pd.Series(
            {
                "lines": len(group),
                "orders": group["Order ID"].nunique(),
                "sales": sales,
                "profit": profit,
                "profit_margin": profit / sales if sales else 0.0,
                "loss_lines": loss_lines,
                "loss_line_rate": loss_lines / len(group),
                "lost_profit": group["loss_profit"].sum(),
            }
        )

    summary = summarize(df).to_frame().T
    summary = summary[
        [
            "lines",
            "orders",
            "sales",
            "profit",
            "profit_margin",
            "loss_lines",
            "loss_line_rate",
            "lost_profit",
        ]
    ]
    summary = summary.round(4)

    discounts = (
        df.groupby("discount_band", observed=False)
        .apply(summarize, include_groups=False)
        .reindex(["0%", "1%-5%", "6%-10%", "más de 10%"])
        .reset_index()
    )
    discounts = discounts[
        [
            "discount_band",
            "lines",
            "sales",
            "profit",
            "profit_margin",
            "loss_line_rate",
            "lost_profit",
        ]
    ].round(4)

    segments = (
        df.groupby(["Customer Segment", "Product Category"])
        .apply(summarize, include_groups=False)
        .reset_index()
    )
    segments = segments[segments["lines"] >= 100]
    segments = (
        segments.sort_values("lost_profit", ascending=False)
        .head(5)
        .reset_index(drop=True)
    )
    segments = segments[
        [
            "Customer Segment",
            "Product Category",
            "lines",
            "sales",
            "profit",
            "profit_margin",
            "lost_profit",
        ]
    ].round(4)

    summary["lines"] = summary["lines"].astype(int)
    summary["orders"] = summary["orders"].astype(int)
    summary["loss_lines"] = summary["loss_lines"].astype(int)
    for table in (discounts, segments):
        table["lines"] = table["lines"].astype(int)

    submission = Path(__file__).resolve().parents[1] / "submission"
    submission.mkdir(parents=True, exist_ok=True)
    summary.to_csv(submission / "profitability_summary.csv", index=False)
    discounts.to_csv(submission / "discount_summary.csv", index=False)
    segments.to_csv(submission / "priority_segments.csv", index=False)

    return summary, discounts, segments


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    for table in pregunta_01():
        print(table.to_string())
