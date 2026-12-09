import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="RSA Data Explorer", page_icon="🇿🇦", layout="wide")

st.title("🇿🇦 South Africa Data Explorer")
st.markdown("Explore official Stats SA data on Unemployment, Divorce, Family Structures, and HIV.")

# Create 4 Tabs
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
    
    csv_path = os.path.join("04_HIV", "hiv_data.csv")
    
    if os.path.exists(csv_path):
        try:
            # 1. Read the file without skipping rows
            df_raw = pd.read_csv(csv_path, header=None)
            
            # 2. Find the row index where the first column is exactly "Year"
            header_row_index = 0
            for i, row in df_raw.iterrows():
                if str(row[0]).strip().lower() == 'year':
                    header_row_index = i
                    break
            
            # 3. Read the CSV again, this time skipping down to the correct header row
            df_hiv = pd.read_csv(csv_path, skiprows=header_row_index)
            df_hiv.columns = df_hiv.columns.str.strip()
            
            # 4. Plot the chart!
            if 'Year' in df_hiv.columns:
                st.write("### HIV Prevalence Over Time (National Estimate)")
                # We select the first numeric column after "Year" to plot
                col_to_plot = df_hiv.columns[1]
                # Clean up data to ensure we only plot numbers
                df_hiv[col_to_plot] = pd.to_numeric(df_hiv[col_to_plot], errors='coerce')
                df_hiv_clean = df_hiv[df_hiv['Year'] >= 2000].dropna(subset=[col_to_plot])
                
                st.line_chart(df_hiv_clean.set_index('Year')[col_to_plot], color="#ff7f0e")
                
                st.divider()
                st.metric(label="Total People Living with HIV (2025 Est.)", value="8.15 Million")
                
                with st.expander("See raw HIV model data"):
                    st.dataframe(df_hiv_clean, width='stretch')
            else:
                st.error("Even with the smart search, we couldn't find the word 'Year' in the first column.")
                st.dataframe(df_raw.head(20)) # Show first 20 rows to debug
                
        except Exception as e:
            st.error(f"Error reading CSV file: {e}")
    else:
        st.warning("HIV CSV file not found in the 04_HIV folder.")