import streamlit as st
import pandas as pd

st.write("Woefie Winkel")

c_points = st.container(border=True)                
with c_points:
    #st.write("Point balance")
    st.metric(label="💵 Balance", value=5, delta=1)

c_shop = st.container(border=True)
with c_shop:
    left, right = st.columns([3,1])
    left.write("🏪 Shop")
    right.button("Add item")


