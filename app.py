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
            # Read the CSV, using row 0 (the first row) as the column headers
            df_hiv = pd.read_csv(csv_path)
            df_hiv.columns = df_hiv.columns.str.strip()
            
            # The years are in the columns, not the rows. 
            # We need to extract the year columns (from column index 3 onwards)
            year_columns = df_hiv.columns[3:] 
            
            # Let's find a specific indicator to plot. 
            # In the screenshot, row 4 is "Infant mortality rate". 
            # Let's find the row that contains "HIV prevalence" or "Total AIDS deaths".
            # For now, let's just grab the first row of data (index 0) as a test.
            
            # We will plot the 4th row (index 3), which seems to be Infant Mortality in your screenshot
            target_row_index = 3 
            indicator_name = str(df_hiv.iloc[target_row_index, 0]) # Gets the name
            data_values = df_hiv.iloc[target_row_index, 3:] # Gets the numbers
            
            # Convert values to numeric, ignoring errors
            data_values = pd.to_numeric(data_values, errors='coerce')
            
            # Create a clean dataframe for plotting
            plot_df = pd.DataFrame({
                'Year': year_columns.astype(int),
                'Value': data_values.values
            }).dropna()
            
            # Filter for years 2000 onwards
            plot_df = plot_df[plot_df['Year'] >= 2000]
            
            st.write(f"### {indicator_name} Over Time (National Estimate)")
            st.line_chart(plot_df.set_index('Year')['Value'], color="#ff7f0e")
            
            st.divider()
            st.info("Tip: Thembisa data is formatted horizontally. We selected the 4th row of data to plot. We can change this to 'HIV Prevalence' once we find its exact row!")
            
            with st.expander("See raw HIV model data"):
                st.dataframe(df_hiv.head(10), width='stretch')
                
        except Exception as e:
            st.error(f"Error reading CSV file: {e}")
    else:
        st.warning("HIV CSV file not found in the 04_HIV folder.")