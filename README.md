# Segmentación de Clientes y Estrategia de Retención con RFM y K-Means

Ver dashboard interactivo: https://segmentacion-clientes-rfm.onrender.com

Análisis de comportamiento de compra sobre el dataset **Online Retail** (392,692 transacciones finales) aplicando métricas **RFM** (*Recency, Frequency, Monetary*), transformación logarítmica (`log1p`), estandarización y agrupamiento **K-Means (`k=4`)**. El **Clúster 0 (VIP)** concentra el **64.9% de los ingresos totales**, permitiendo priorizar retención, *cross-selling* y campañas de reactivación con base en datos.

---

## Hallazgos Clave

* **Concentración de ingresos:** El **Clúster 0 (Campeones / VIP)** aporta el **64.9%** de los ingresos totales, por lo que proteger su recurrencia y experiencia de compra es la palanca financiera principal.
* **Oportunidades por segmento:** Combinar frecuencia, gasto y recencia separa a los clientes de alto valor de aquellos con compras recurrentes de ticket moderado, clientes en riesgo de abandono y compradores esporádicos o recientes.
* **Preprocesamiento adecuado para clustering:** Las métricas RFM presentan fuerte asimetría positiva; aplicar `log1p` y escalado previo evita que montos extremos dominen la distancia euclidiana en K-Means.

---

## Segmentos de Clientes (`k = 4`)

| Segmento | Perfil de Comportamiento | Enfoque Comercial Sugerido |
| :--- | :--- | :--- |
| **Clúster 0 — Campeones / VIP** | Alta frecuencia, gasto acumulado elevado y actividad reciente (**64.9%** de los ingresos). | Programa de lealtad prioritario, lanzamientos anticipados y beneficios sin erosionar margen con descuentos innecesarios. |
| **Clúster 1 — Clientes Leales** | Compras constantes con ticket promedio moderado y recurrencia estable. | Impulsar *cross-selling*, productos complementarios y paquetes para elevar el valor por orden. |
| **Clúster 2 — En Riesgo / Dormidos** | Historial valioso previo, pero con mayor tiempo transcurrido desde su última compra. | Campañas segmentadas de reactivación con incentivos acotados antes de perder la relación. |
| **Clúster 3 — Nuevos / Ocasionales** | Baja frecuencia y monto acumulado menor; compras recientes o puntuales. | Secuencia de bienvenida, recomendaciones guiadas y estímulos para concretar la segunda compra. |

---

## Estructura del Repositorio

```text
segmentacion-clientes-rfm/
├── data/                  # Ignorado en Git (archivos de entrada y salidas locales)
├── notebooks/             # Notebook principal del análisis y modelado RFM + K-Means
├── reports/
│   └── figures/           # Gráficas exportadas del análisis
├── .gitignore
├── README.md
└── requirements.txt