import streamlit as st
import pandas as pd
import plotly.express as px

# CONFIGURACIÓN
st.set_page_config(
    page_title="ESG Data Explorer",
    layout="wide"
)

# TÍTULO
st.title("ESG Data Explorer")
st.markdown("Dashboard interactivo de sostenibilidad global")

# CARGAR DATASET
df = pd.read_csv("esg_data.csv")

# SIDEBAR
st.sidebar.header("Filtros")

year_range = st.sidebar.slider(
    "Rango de años",
    int(df["year"].min()),
    int(df["year"].max()),
    (
        int(df["year"].min()),
        int(df["year"].max())
    )
)

continents = st.sidebar.multiselect(
    "Continentes",
    df["continent"].unique(),
    default=df["continent"].unique()
)

countries = st.sidebar.multiselect(
    "Países",
    df["country"].unique(),
    default=df["country"].unique()
)

# FILTRADO
filtered_df = df[
    (df["year"] >= year_range[0]) &
    (df["year"] <= year_range[1]) &
    (df["continent"].isin(continents)) &
    (df["country"].isin(countries))
]

# KPIs
st.subheader("Indicadores Clave")

col1, col2, col3, col4 = st.columns(4)

avg_co2 = filtered_df["co2"].mean()
avg_gdp = filtered_df["gdp"].mean()
avg_life = filtered_df["life_expectancy"].mean()
avg_renewable = filtered_df["renewable_energy"].mean()

col1.metric(
    "CO2 Promedio",
    f"{avg_co2:.2f}"
)

col2.metric(
    "PIB Promedio",
    f"${avg_gdp:,.0f}"
)

col3.metric(
    "Esperanza de Vida",
    f"{avg_life:.1f} años"
)

col4.metric(
    "Energía Renovable",
    f"{avg_renewable:.1f}%"
)

# SCATTER PLOT
st.subheader("Relación entre PIB y CO2")

scatter_fig = px.scatter(
    filtered_df,
    x="gdp",
    y="co2",
    size="population",
    color="continent",
    hover_name="country",
    animation_frame="year",
    log_x=True,
    size_max=60,
    title="PIB vs Emisiones de CO2"
)

st.plotly_chart(
    scatter_fig,
    use_container_width=True
)

# MAPA
st.subheader("Mapa Mundial de Contaminación")

map_fig = px.choropleth(
    filtered_df,
    locations="iso_code",
    color="co2",
    hover_name="country",
    animation_frame="year",
    color_continuous_scale="Reds",
    title="Emisiones de CO2 por País"
)

st.plotly_chart(
    map_fig,
    use_container_width=True
)

# TABLA
st.subheader("Datos Filtrados")

st.dataframe(filtered_df)

# IA NARRATIVA
st.subheader("Resumen Ejecutivo IA")

if st.button("Generar Resumen"):

    resumen = f"""
    El análisis ESG muestra que el promedio de emisiones CO2 es de
    {avg_co2:.2f}, mientras que el PIB promedio alcanza
    ${avg_gdp:,.0f}.

    Los países con mayor crecimiento económico presentan una tendencia
    de incremento en emisiones contaminantes.

    También se observa que las regiones con mayor porcentaje de energía
    renovable mantienen mejores indicadores ambientales y sociales.

    La visualización permite identificar patrones globales de sostenibilidad
    y evaluar riesgos ambientales asociados al desarrollo económico.
    """

    st.success(resumen)