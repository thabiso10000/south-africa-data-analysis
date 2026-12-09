import streamlit as st
import pandas as pd
import os
import plotly.express as px

st.set_page_config(page_title="RSA Data Explorer", page_icon="🇿🇦", layout="wide")


# --- CUSTOM CSS ---
st.markdown("""
    <style>
    /* Main background color */
    .stApp {
        background-color: #0E1117;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #1a3622; /* Dark South African Green */
        color: white;
    }
    
    /* Make headers bolder */
    h1, h2, h3 {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    
    /* Metric styling */
    [data-testid="stMetricValue"] {
        color: #4CAF50 !important; /* Green text for metrics */
        font-size: 2.5rem !important;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab"] {
        font-size: 1.1rem;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)
# --- END CUSTOM CSS ---

st.title("🇿🇦 South Africa Data Explorer")
st.markdown("Explore official Stats SA data on Unemployment, Divorce, Family Structures, and HIV.")
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📉 Unemployment", "👶 Youth Unemployment", "💔 Divorce", "👨‍👩‍👧 Children", "🦠 HIV/AIDS", "💬 Ask the Data"])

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
        
        # --- MAP CODE ---
        prov_coords = {
            'Western Cape': [-33.2277, 21.8569],
            'Eastern Cape': [-32.2968, 26.4194],
            'Northern Cape': [-29.0497, 21.8492],
            'Free State': [-28.4541, 26.7968],
            'KwaZulu-Natal': [-28.5306, 30.8958],
            'North West': [-26.6638, 25.2837],
            'Gauteng': [-26.2707, 28.1122],
            'Mpumalanga': [-25.5650, 30.5279],
            'Limpopo': [-23.4013, 29.4179]
        }
        df_unemp['Lat'] = df_unemp['Province'].map(lambda x: prov_coords.get(x, [0,0])[0])
        df_unemp['Lon'] = df_unemp['Province'].map(lambda x: prov_coords.get(x, [0,0])[1])

        fig = px.scatter_geo(
            df_unemp, 
            lat='Lat', 
            lon='Lon', 
            hover_name='Province',
            size='Unemployment Rate (%)',
            color='Unemployment Rate (%)',
            color_continuous_scale='Reds',
            projection='natural earth',
        )
        fig.update_geos(
            center=dict(lat=-29, lon=24),
            projection_scale=4, # Zoomed in a bit more for SA
            showcountries=True, 
            countrycolor="gray"
        )
        st.plotly_chart(fig, use_container_width=True)
        # --- END MAP CODE ---

        # --- NEW: COMPARE PROVINCES TOOL ---
        st.divider()
        st.subheader("🔀 Compare Two Provinces")
        
        all_provinces = df_unemp['Province'].tolist()
        
        col_a, col_b = st.columns(2)
        with col_a:
            prov_a = st.selectbox("Select Province A", all_provinces, index=0)
        with col_b:
            prov_b = st.selectbox("Select Province B", all_provinces, index=1)
            
        rate_a = df_unemp[df_unemp['Province'] == prov_a]['Unemployment Rate (%)'].values[0]
        rate_b = df_unemp[df_unemp['Province'] == prov_b]['Unemployment Rate (%)'].values[0]
        
        col_metric_a, col_metric_b = st.columns(2)
        with col_metric_a:
            st.metric(label=f"{prov_a}", value=f"{rate_a}%")
        with col_metric_b:
            st.metric(label=f"{prov_b}", value=f"{rate_b}%")
            
        st.info(f"The difference in unemployment between **{prov_a}** and **{prov_b}** is **{abs(round(rate_a - rate_b, 1))}%**.")
        # --- END OF COMPARE TOOL ---

        with st.expander("See raw data table"):
            st.dataframe(df_unemp, width='stretch')
        
        st.download_button(
            label="📥 Download Unemployment CSV",
            data=df_unemp.to_csv(index=False).encode('utf-8'),
            file_name='unemployment_by_province.csv',
            mime='text/csv',
        )
    else:
        st.warning("Unemployment data not found.")

# --- TAB 2: YOUTH UNEMPLOYMENT ---
with tab2:
    st.header("Youth Unemployment (Ages 18-35)")
    csv_path = os.path.join("01_Unemployment", "youth_unemployment.csv")
    if os.path.exists(csv_path):
        df_youth = pd.read_csv(csv_path)
        youth_rate = df_youth['Percentage'].values[0]
        st.metric(label="Youth Unemployment Rate", value=f"{youth_rate}%")
        st.info("This is significantly higher than the national average of 33.7%. Youth unemployment is a critical challenge in South Africa.")
        st.divider()
        st.dataframe(df_youth, width='stretch')
        
        st.download_button(
            label="📥 Download Youth Data CSV",
            data=df_youth.to_csv(index=False).encode('utf-8'),
            file_name='youth_unemployment.csv',
            mime='text/csv',
        )
    else:
        st.warning("Youth data not found.")

# --- TAB 3: DIVORCE ---
with tab3:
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
            
        st.download_button(
            label="📥 Download Divorce Reasons CSV",
            data=df_div.to_csv(index=False).encode('utf-8'),
            file_name='divorces_by_reason.csv',
            mime='text/csv',
        )
    else:
        st.warning("Divorce data not found.")

# --- TAB 4: CHILDREN ---
with tab4:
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
        
        st.download_button(
            label="📥 Download Children Data CSV",
            data=df_child.to_csv(index=False).encode('utf-8'),
            file_name='children_living_arrangements.csv',
            mime='text/csv',
        )
    else:
        st.warning("Children data not found.")

# --- TAB 5: HIV/AIDS ---
with tab5:
    st.header("HIV Prevalence in South Africa (Thembisa Model)")
    st.markdown("Estimated percentage of the total population living with HIV.")
    
    csv_path = os.path.join("04_HIV", "hiv_data.csv")
    
    if os.path.exists(csv_path):
        try:
            df_hiv = pd.read_csv(csv_path)
            df_hiv.columns = df_hiv.columns.str.strip()
            
            target_row_index = 375  
            start_col_index = 3     
            
            raw_years = df_hiv.columns[start_col_index:]
            clean_years = []
            for col in raw_years:
                try:
                    year_val = int(col)
                    clean_years.append(year_val)
                except ValueError:
                    pass
            
            data_values = df_hiv.iloc[target_row_index, start_col_index : start_col_index + len(clean_years)]
            data_values = pd.to_numeric(data_values, errors='coerce')
            
            plot_df = pd.DataFrame({
                'Year': clean_years,
                'Value': data_values.values
            }).dropna()
            
            if not plot_df.empty:
                plot_df = plot_df[plot_df['Year'] >= 2000]
                st.write("### HIV Prevalence Over Time (National)")
                st.line_chart(plot_df.set_index('Year')['Value'], color="#ff7f0e")
            
            st.divider()
            st.metric(label="Total People Living with HIV (2025 Est.)", value="8.15 Million")
            
            with st.expander("See raw HIV model data"):
                st.dataframe(df_hiv.iloc[374:380], width='stretch')
                
        except Exception as e:
            st.error(f"Error reading CSV file: {e}")
    else:
        st.warning("HIV CSV file not found in the 04_HIV folder.")

        # --- TAB 6: DATA CHATBOT ---
with tab6:
    st.header("💬 Ask the Data")
    st.markdown("Ask simple questions about the unemployment data (e.g., 'What is the rate in Gauteng?' or 'Which province is the highest?')")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Ask a question..."):
        # Display user message
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Generate response
        prompt_lower = prompt.lower()
        response = "I'm sorry, I only understand simple questions about the unemployment data right now! Try asking about a specific province."
        
        # Check if they asked for highest/lowest
        if "highest" in prompt_lower:
            response = "The province with the highest unemployment rate is **Eastern Cape** at **44.1%**."
        elif "lowest" in prompt_lower:
            response = "The province with the lowest unemployment rate is **Western Cape** at **19.1%**."
        elif "national" in prompt_lower or "average" in prompt_lower:
            response = "The national average unemployment rate is **33.7%**."
        else:
            # Check if they named a specific province
            csv_path = os.path.join("01_Unemployment", "unemployment_by_province.csv")
            if os.path.exists(csv_path):
                df_unemp = pd.read_csv(csv_path)
                for prov in df_unemp['Province']:
                    if prov.lower() in prompt_lower:
                        rate = df_unemp[df_unemp['Province'] == prov]['Unemployment Rate (%)'].values[0]
                        response = f"The unemployment rate in **{prov}** is **{rate}%**."
                        break

        # Display assistant response
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

st.sidebar.success("Data sourced directly from Statistics South Africa (Stats SA) and Thembisa.")