import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

h1, h2, h3 {
    color: #FFFFFF;
}

.stMetric {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.3);
}

.css-1d391kg {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("📊 Sales & Revenue Analysis Dashboard")

st.write("Upload your sales dataset and generate business insights instantly.")

# Sidebar
st.sidebar.header("Upload File")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    # Read File
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    else:
        df = pd.read_excel(uploaded_file)

    # Clean Data
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    # Convert Date
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])

    # Sidebar Filters
    st.sidebar.header("Filters")

    if 'Region' in df.columns:
        region = st.sidebar.multiselect(
            "Select Region",
            df['Region'].unique(),
            default=df['Region'].unique()
        )

        df = df[df['Region'].isin(region)]

    # KPIs
    total_sales = df['Sales'].sum()
    total_orders = df['Order ID'].nunique()
    total_quantity = df['Quantity'].sum()

    # KPI Section
    st.subheader("Key Performance Indicators")

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Total Revenue", f"₹{total_sales:,.2f}")
    col2.metric("📦 Total Orders", total_orders)
    col3.metric("🛒 Total Quantity", total_quantity)

    st.divider()

    # Charts Row 1
    col4, col5 = st.columns(2)

    # Monthly Sales Trend
    with col4:

        if 'Date' in df.columns:

            st.subheader("📈 Monthly Revenue Trend")

            df['Month'] = df['Date'].dt.strftime('%b')

            monthly_sales = df.groupby('Month')['Sales'].sum()

            fig, ax = plt.subplots(figsize=(6,4))

            monthly_sales.plot(
                kind='line',
                marker='o',
                linewidth=3,
                ax=ax
            )

            ax.set_xlabel("Month")
            ax.set_ylabel("Revenue")

            st.pyplot(fig)

    # Top Products
    with col5:

        if 'Product' in df.columns:

            st.subheader("🏆 Top Products")

            top_products = (
                df.groupby('Product')['Sales']
                .sum()
                .sort_values(ascending=False)
                .head(5)
            )

            fig2, ax2 = plt.subplots(figsize=(6,4))

            top_products.plot(
                kind='bar',
                ax=ax2
            )

            ax2.set_xlabel("Products")
            ax2.set_ylabel("Sales")

            st.pyplot(fig2)

    st.divider()

    # Region-wise Sales
    if 'Region' in df.columns:

        st.subheader("🌍 Region-wise Sales")

        region_sales = df.groupby('Region')['Sales'].sum()

        fig3, ax3 = plt.subplots(figsize=(5,5))

        region_sales.plot(
            kind='pie',
            autopct='%1.1f%%',
            ax=ax3
        )

        ax3.set_ylabel("")

        st.pyplot(fig3)

    st.divider()

    # Final Report
    st.subheader("📑 Final Business Report")

    highest_product = (
        df.groupby('Product')['Sales']
        .sum()
        .idxmax()
        if 'Product' in df.columns
        else "N/A"
    )

    top_region = (
        df.groupby('Region')['Sales']
        .sum()
        .idxmax()
        if 'Region' in df.columns
        else "N/A"
    )

    st.success(f"Total Revenue Generated: ₹{total_sales:,.2f}")

    st.info(f"Highest Selling Product: {highest_product}")

    st.warning(f"Best Performing Region: {top_region}")

    st.write("Dashboard generated successfully ✅")

else:

    st.info("👈 Upload a sales dataset from the sidebar to begin.")