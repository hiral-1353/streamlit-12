import streamlit as st
import requests

st.set_page_config(page_title = "App")

pg = st.navigation([st.Page("page_1.py")])
pg.run()

st.title("PokeAPI")

response = requests.get("https://pokeapi.co/api/v2/pokemon/ditto")
data = response.json()