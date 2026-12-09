import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="RSA Data Explorer", page_icon="🇿🇦", layout="wide")

st.title("🇿🇦 South Africa Data Explorer")
st.markdown("Explore official Stats SA data on Unemployment, Divorce, Family Structures, and HIV.")

# Create 4 Tabs now!
tab1, tab2, tab3, tab4 = st.tabs(["📉 Unemployment", "💔 Divorce", "👨‍👩‍👧 Children", "🦠 HIV/AIDS"])

# --- TAB 1: UNEMPLOYMENT ---
with tab1:
    st.header("Unemployment by Province (Q3 2026)")
    csv_path = os.path.join("01_Unemployment", "unemployment_by_province.csv")
    if os.path.exists(csv_path):
        df_unemp = pd.read_csv(csv_path)
        col1, col2, col3 = st.columns(3)
        col1.metric(label="National Average", value="33.7%")
        col2.metric(label="Highest Province", value="Eastern Cape", delta="44.1%", delta_color="inverse")
        col3.metric(label="Lowest Province", value="Western Cape", delta="19.1%", delta_color="normal")
        st.divider()
        st.bar_chart(df_unemp.set_index('Province'), color="#1f77b4")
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
        mother_only = df_child[df_child['Category'] == 'Mother Only']['Percentage'].values[0]
        both_parents = df_child[df_child['Category'] == 'Both Parents']['Percentage'].values[0]
        col1, col2 = st.columns(2)
        col1.metric(label="Live with Mother Only", value=f"{mother_only}%")
        col2.metric(label="Live with Both Parents", value=f"{both_parents}%")
        st.divider()
        st.subheader("Percentage Breakdown")
        st.dataframe(df_child, width='stretch')
        st.bar_chart(df_child.set_index('Category'), y='Percentage', color="#2ca02c")
    else:
        st.warning("Children data not found.")

# --- TAB 4: HIV/AIDS ---
with tab4:
    st.header("HIV Prevalence in South Africa (Thembisa Model)")
    st.markdown("Estimated percentage of the total population living with HIV.")
    
    # Point to the Thembisa Excel file you downloaded
    excel_path = os.path.join("04_HIV", "ProvOutput5.0_final.xlsx")
    
    if os.path.exists(excel_path):
        try:
            # We read the Excel file. Thembisa usually has the data in the first sheet.
            # We skip the first few rows because they often contain titles/notes.
            df_hiv = pd.read_excel(excel_path, sheet_name=0, skiprows=6)
            
            # Clean up column names (remove trailing spaces)
            df_hiv.columns = df_hiv.columns.str.strip()
            
            # We want to find the National Prevalence column. 
            # Often it's called "National" or "Total". Let's look for the Year column first.
            if 'Year' in df_hiv.columns:
                # If there is a specific column for national prevalence, use it. 
                # If not, we will just show the first data column available.
                st.write("### HIV Prevalence Over Time (National Estimate)")
                
                # Show the data in a line chart (using the first available data column after Year)
                # Note: If the column name is different, you can change it here.
                col_to_plot = df_hiv.columns[1] # Usually the first column after 'Year'
                
                # Filter data from 2000 onwards for a cleaner chart
                df_hiv_clean = df_hiv[df_hiv['Year'] >= 2000]
                
                # Create the line chart
                st.line_chart(df_hiv_clean.set_index('Year')[col_to_plot], color="#ff7f0e")
                
                st.divider()
                st.metric(label="Total People Living with HIV (2025 Est.)", value="8.15 Million")
                
                with st.expander("See raw HIV model data"):
                    st.dataframe(df_hiv_clean, width='stretch')
            else:
                st.warning("Could not find the 'Year' column in the Excel file.")
                
        except Exception as e:
            st.error(f"Error reading Excel file: {e}")
            st.info("Make sure 'openpyxl' is installed: pip install openpyxl")
    else:
        st.warning("HIV Excel file not found in the 04_HIV folder.")

st.sidebar.success("Data sourced directly from Statistics South Africa (Stats SA) and Thembisa.")