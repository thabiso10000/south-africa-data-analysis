import streamlit as st
import pandas as pd
import os

# Set page config
st.set_page_config(page_title="RSA Data Explorer", page_icon="🇿🇦", layout="wide")

st.title("🇿🇦 South Africa Data Explorer")
st.markdown("Explore official Stats SA data on Unemployment, Divorce, and Family Structures.")

# Create tabs for the different topics
tab1, tab2, tab3 = st.tabs(["📉 Unemployment", "💔 Divorce", "👨‍👩‍👧 Children"])

with tab1:
    st.header("Unemployment by Province (Q3 2026)")
    csv_path = os.path.join("01_Unemployment", "unemployment_by_province.csv")
    if os.path.exists(csv_path):
        df_unemp = pd.read_csv(csv_path)
        st.bar_chart(df_unemp.set_index('Province'))
        st.dataframe(df_unemp, use_container_width=True)
    else:
        st.warning("Unemployment data not found. Run the script first!")

with tab2:
    st.header("Divorces by Reason (2024)")
    csv_path = os.path.join("02_Marriage_Divorce", "divorces_by_reason.csv")
    if os.path.exists(csv_path):
        df_div = pd.read_csv(csv_path)
        st.bar_chart(df_div.set_index('Reason'))
        st.dataframe(df_div, use_container_width=True)
    else:
        st.warning("Divorce data not found.")

with tab3:
    st.header("Living Arrangements of Children (2025)")
    csv_path = os.path.join("03_Children_Household", "children_living_arrangements.csv")
    if os.path.exists(csv_path):
        df_child = pd.read_csv(csv_path)
        st.dataframe(df_child, use_container_width=True)
        st.info("Tip: We can add a pie chart here later if you want!")
    else:
        st.warning("Children data not found.")

st.sidebar.success("Data sourced directly from Statistics South Africa (Stats SA).")