import streamlit as st
import pandas as pd
import geopandas as gpd
import folium
from streamlit_folium import st_folium
import plotly.express as px

st.set_page_config(page_title="Karnataka Chatbot", layout="wide")

st.title("🤖 Karnataka Administrative Chatbot")

@st.cache_data
def load_population():
    return pd.read_csv("karnataka_population.csv")

@st.cache_data
def load_geojson():
    return gpd.read_file("karnataka_districts.geojson")

population_df = load_population()
geo_df = load_geojson()

user_q = st.text_input("Ask me about Karnataka districts (e.g., population of Mysuru):")

if user_q:
    matched = None
    for dist in population_df["District"]:
        if dist.lower() in user_q.lower():
            matched = dist
            break

    if matched:
        pop = population_df.loc[population_df["District"] == matched, "Population"].values[0]
        st.success(f"📊 Population of {matched}: {pop:,}")
    else:
        st.warning("I couldn't find that district in the dataset.")

st.subheader("🗺️ Karnataka District Population Map")

geo_merged = geo_df.merge(population_df, left_on="DISTRICT", right_on="District", how="left")
m = folium.Map(location=[15.5, 76], zoom_start=6)
folium.Choropleth(
    geo_data=geo_merged,
    data=geo_merged,
    columns=["District", "Population"],
    key_on="feature.properties.DISTRICT",
    fill_color="YlOrRd",
    legend_name="Population"
).add_to(m)

st_folium(m, width=700, height=500)

st.subheader("📈 Population by District")
fig = px.bar(population_df, x="District", y="Population", title="Karnataka District Population")
st.plotly_chart(fig, use_container_width=True)
