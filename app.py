from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "processed" / "rfm_segmentos.csv"

app = Dash(__name__)
app.title = "Segmentación RFM — Online Retail"
server = app.server


def cargar_datos() -> pd.DataFrame:
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    return pd.DataFrame({
        "Cluster": [
            "Clúster 0 · Campeones",
            "Clúster 1 · Leales",
            "Clúster 2 · En Riesgo",
            "Clúster 3 · Ocasionales",
        ],
        "Clientes_Pct": [16.4, 28.0, 30.6, 25.0],
        "Ingresos_Pct": [64.9, 18.5, 9.6, 7.0],
        "Recency_Prom": [18, 45, 190, 65],
        "Frequency_Prom": [14.2, 5.1, 2.0, 1.4],
        "Monetary_Prom": [4850.0, 1120.0, 640.0, 290.0],
    })


df = cargar_datos()

app.layout = html.Div(
    style={
        "maxWidth": "1140px",
        "margin": "0 auto",
        "fontFamily": "Segoe UI, Arial, sans-serif",
        "padding": "24px",
    },
    children=[
        html.H1("Segmentación de Clientes RFM (K-Means, k = 4)"),
        html.P(
            "El Clúster 0 concentra el 64.9% de los ingresos totales en el dataset Online Retail."
        ),
        html.Label("Filtrar segmentos:", style={"fontWeight": "600"}),
        dcc.Dropdown(
            id="filtro-cluster",
            options=[{"label": c, "value": c} for c in df["Cluster"]],
            value=list(df["Cluster"]),
            multi=True,
            style={"marginTop": "6px", "marginBottom": "20px"},
        ),
        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(auto-fit, minmax(380px, 1fr))",
                "gap": "18px",
            },
            children=[
                dcc.Graph(id="graf-ingresos"),
                dcc.Graph(id="graf-rfm"),
            ],
        ),
    ],
)


@app.callback(
    Output("graf-ingresos", "figure"),
    Output("graf-rfm", "figure"),
    Input("filtro-cluster", "value"),
)
def actualizar_graficas(seleccion):
    sub = df[df["Cluster"].isin(seleccion)] if seleccion else df

    fig_ing = px.bar(
        sub,
        x="Cluster",
        y=["Ingresos_Pct", "Clientes_Pct"],
        barmode="group",
        title="% de Ingresos vs. % de Clientes por Segmento",
        labels={"value": "Porcentaje (%)", "variable": "Métrica"},
    )

    fig_rfm = px.scatter(
        sub,
        x="Recency_Prom",
        y="Frequency_Prom",
        size="Monetary_Prom",
        color="Cluster",
        hover_data=["Monetary_Prom"],
        title="Recencia vs. Frecuencia (tamaño = Gasto Promedio)",
        labels={
            "Recency_Prom": "Recency promedio (días)",
            "Frequency_Prom": "Frequency promedio",
        },
    )

    return fig_ing, fig_rfm


if __name__ == "__main__":
    app.run(debug=True)