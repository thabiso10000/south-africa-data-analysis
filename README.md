# 🇿🇦 South Africa Data Explorer

An interactive data dashboard built with Python and Streamlit, analyzing official socio-economic data from Statistics South Africa (Stats SA).

## 🚀 Live Demo
**[Click here to view the live dashboard!](https://south-africa-data-analysis-mqdjjaldgzbvkhbzvzgw.streamlit.app/)**

## 📊 What does this app do?
This project uses raw microdata from Stats SA to calculate and visualize:
1. **Unemployment Rate by Province** (Quarterly Labour Force Survey 2026)
2. **Divorce Statistics and Reasons** (Marriages and Divorces 2024)
3. **Living Arrangements of Children** (General Household Survey 2025) - showing the percentage of children living with single parents.

## 🛠️ Technologies Used
*   **Python** (Pandas, Pyreadstat)
*   **Streamlit** (Frontend Dashboard)
*   **Git & GitHub** (Version Control)

## 💻 How to run this locally
1. Clone this repository.
2. Install the required packages:
   `pip install pandas pyreadstat streamlit`
3. Download the raw `.dta` data files from the [DataFirst Data Repository](https://www.datafirst.uct.ac.za/dataportal/).
4. Run the analysis scripts (e.g., `python analyze.py`) to generate the summary CSVs.
5. Launch the dashboard:
   `python -m streamlit run app.py`

## 📄 Data Source
All raw data is sourced directly from **Statistics South Africa (Stats SA)** via the DataFirst microdata repository.