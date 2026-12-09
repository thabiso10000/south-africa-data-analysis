import streamlit as st
import pandas as pd
import os

# Set page config (Adding a nice icon)
st.set_page_config(page_title="RSA Data Explorer", page_icon="🇿🇦", layout="wide")

# Fixed the ZA flag typo here!
st.title("🇿🇦 South Africa Data Explorer")
st.markdown("Explore official Stats SA data on Unemployment, Divorce, and Family Structures.")

# Create tabs
tab1, tab2, tab3 = st.tabs(["📉 Unemployment", "💔 Divorce", "👨‍👩‍👧 Children"])

# --- TAB 1: UNEMPLOYMENT ---
with tab1:
    st.header("Unemployment by Province (Q3 2026)")
    csv_path = os.path.join("01_Unemployment", "unemployment_by_province.csv")
    
    if os.path.exists(csv_path):
        df_unemp = pd.read_csv(csv_path)
        
        # NEW: Add big Metrics at the top
        col1, col2, col3 = st.columns(3)
        col1.metric(label="National Average", value="33.7%")
        col2.metric(label="Highest Province", value="Eastern Cape", delta="44.1%", delta_color="inverse")
        col3.metric(label="Lowest Province", value="Western Cape", delta="19.1%", delta_color="normal")
        
        st.divider() # Adds a nice line
        
        # Show the bar chart
        st.bar_chart(df_unemp.set_index('Province'), color="#1f77b4")
        
        # Show the data
        with st.expander("See raw data table"):
            st.dataframe(df_unemp, width='stretch')
    else:
        st.warning("Unemployment data not found.")

# --- TAB 2: DIVORCE ---
with tab2:
    st.header("Divorces by Reason (2024)")
    csv_path = os.path.join("02_Marriage_Divorce", "divorces_by_reason.csv")
    
    if os.path.exists(csv_path):
        df_div = pd.read_csv(csv_path)
        
        # NEW: Add big Metrics
        total_divorces = df_div['Total Divorces'].sum()
        unspecified = df_div[df_div['Reason'] == 'Unspecified / Not Stated']['Total Divorces'].values[0]
        
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Total Divorces", value=f"{total_divorces:,}")
        col2.metric(label="Unspecified Reasons", value=f"{unspecified:,}")
        col3.metric(label="Top Specified Reason", value="Adultery", delta="4,527 cases")
        
        st.divider()
        
        st.bar_chart(df_div.set_index('Reason'), color="#ff4b4b")
        
        with st.expander("See raw data table"):
            st.dataframe(df_div, width='stretch')
    else:
        st.warning("Divorce data not found.")

# --- TAB 3: CHILDREN ---
with tab3:
    st.header("Living Arrangements of Children (2025)")
    csv_path = os.path.join("03_Children_Household", "children_living_arrangements.csv")
    
    if os.path.exists(csv_path):
        df_child = pd.read_csv(csv_path)
        
        # NEW: Add big Metrics
        mother_only = df_child[df_child['Category'] == 'Mother Only']['Percentage'].values[0]
        both_parents = df_child[df_child['Category'] == 'Both Parents']['Percentage'].values[0]
        
        col1, col2 = st.columns(2)
        col1.metric(label="Live with Mother Only", value=f"{mother_only}%")
        col2.metric(label="Live with Both Parents", value=f"{both_parents}%")
        
        st.divider()
        
        # NEW: Use a pie chart instead of just a table
        st.subheader("Percentage Breakdown")
        # We use Streamlit's built-in pie chart for this
        st.dataframe(df_child, width='stretch')
        
        # Note: Streamlit's native charts don't do pie charts easily without altair, 
        # so we will use a bar chart with different colors here for now.
        st.bar_chart(df_child.set_index('Category'), y='Percentage', color="#2ca02c")

    else:
        st.warning("Children data not found.")

st.sidebar.success("Data sourced directly from Statistics South Africa (Stats SA).")