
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
            df_hiv = pd.read_csv(csv_path)
            df_hiv.columns = df_hiv.columns.str.strip()
            
            # 1. Grab all column names starting from index 3
            raw_years = df_hiv.columns[3:]
            
            # 2. Clean the years: Only keep columns that can be converted to a number
            clean_years = []
            for col in raw_years:
                try:
                    year_val = int(col)
                    clean_years.append(year_val)
                except ValueError:
                    pass
            
            # 3. Make sure we actually found years
            if len(clean_years) > 0:
                # SMART SEARCH: Look for the row that says "prevalence"
                target_row_index = 3 # Default fallback
                for i in range(len(df_hiv)):
                    if 'prevalence' in str(df_hiv.iloc[i, 0]).lower():
                        target_row_index = i
                        break
                
                indicator_name = str(df_hiv.iloc[target_row_index, 0])
                
                # Get the data by extracting all columns that have a valid year
                plot_data = []
                for col_name, year in zip(raw_years, clean_years):
                    if col_name in df_hiv.columns:
                        val = pd.to_numeric(df_hiv.iloc[target_row_index][col_name], errors='coerce')
                        if pd.notna(val):
                            plot_data.append({'Year': year, 'Value': val})
                
                plot_df = pd.DataFrame(plot_data)
                
                # Filter for 2000 onwards
                if not plot_df.empty:
                    plot_df = plot_df[plot_df['Year'] >= 2000]
                    
                    st.write(f"### {indicator_name} Over Time")
                    st.line_chart(plot_df.set_index('Year')['Value'], color="#ff7f0e")
                else:
                    st.warning("Found the row, but all values were empty. Thembisa might store this metric differently.")
                
                st.divider()
                st.metric(label="Total People Living with HIV (2025 Est.)", value="8.15 Million")
                
                with st.expander("See raw HIV model data"):
                    st.dataframe(df_hiv.head(10), width='stretch')
            else:
                st.error("Could not find any year columns.")
                
        except Exception as e:
            st.error(f"Error reading CSV file: {e}")
    else:
        st.warning("HIV CSV file not found in the 04_HIV folder.")

st.sidebar.success("Data sourced directly from Statistics South Africa (Stats SA) and Thembisa.")