# Complete Professional Dashboard
app_code = """
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(
    page_title="Myntra Analytics Dashboard",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Myntra Sales Analytics Dashboard")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    try:
        orders = pd.read_csv('cleaned_orders.csv')
        products = pd.read_csv('cleaned_products.csv')
        customers = pd.read_csv('cleaned_customers.csv')
        
        df = orders.merge(products, on='Product_ID')
        df = df.merge(customers, on='Customer_ID')
        df['Date'] = pd.to_datetime(df['Date'])
        return df
    except:
        # Fallback sample data
        dates = pd.date_range(start='2023-01-01', periods=100, freq='D')
        df = pd.DataFrame({
            'Date': np.random.choice(dates, 500),
            'Revenue': np.random.randint(100, 5000, 500),
            'Category': np.random.choice(['Men', 'Women', 'Kids', 'Beauty'], 500),
            'Brand_Name': np.random.choice(['Roadster', 'Puma', 'Adidas', 'H&M', 'Levis'], 500),
            'City': np.random.choice(['Mumbai', 'Pune', 'Delhi', 'Bangalore', 'Hyderabad'], 500),
            'Ratings': np.random.choice([1,2,3,4,5], 500, p=[0.05,0.1,0.2,0.35,0.3]),
            'Size': np.random.choice(['S', 'M', 'L', 'XL', '40', '42'], 500),
            'Discount%': np.random.uniform(0, 0.5, 500)
        })
        return df

df = load_data()

# Sidebar filters
st.sidebar.header("🎯 Filters")

if 'Date' in df.columns:
    min_date = df['Date'].min().date()
    max_date = df['Date'].max().date()
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    df = df[(df['Date'].dt.date >= date_range[0]) & (df['Date'].dt.date <= date_range[1])]

if 'Category' in df.columns:
    categories = ['All'] + sorted(df['Category'].unique().tolist())
    category = st.sidebar.selectbox("Category", categories)
    if category != 'All':
        df = df[df['Category'] == category]

if 'Brand_Name' in df.columns:
    brands = ['All'] + sorted(df['Brand_Name'].unique().tolist())
    brand = st.sidebar.selectbox("Brand", brands)
    if brand != 'All':
        df = df[df['Brand_Name'] == brand]

# KPIs
st.subheader("📊 Key Performance Indicators")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_revenue = df['Revenue'].sum() if 'Revenue' in df.columns else 0
    st.metric("💰 Revenue", f"₹{total_revenue:,.0f}")

with col2:
    total_orders = len(df)
    st.metric("📦 Orders", f"{total_orders:,}")

with col3:
    avg_order = df['Revenue'].mean() if 'Revenue' in df.columns else 0
    st.metric("🛒 Avg Order", f"₹{avg_order:,.0f}")

with col4:
    avg_rating = df['Ratings'].mean() if 'Ratings' in df.columns else 0
    st.metric("⭐ Avg Rating", f"{avg_rating:.1f}")

with col5:
    avg_discount = df['Discount%'].mean() if 'Discount%' in df.columns else 0
    st.metric("🏷️ Avg Discount", f"{avg_discount*100:.0f}%")

st.markdown("---")

# Charts - Row 1
col1, col2 = st.columns(2)

with col1:
    st.subheader("Revenue by Category")
    if 'Category' in df.columns and 'Revenue' in df.columns:
        cat_data = df.groupby('Category')['Revenue'].sum().sort_values(ascending=True)
        fig = px.bar(cat_data, title="Revenue by Category", color=cat_data.values, color_continuous_scale='Viridis')
        st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Top 10 Brands")
    if 'Brand_Name' in df.columns and 'Revenue' in df.columns:
        brand_data = df.groupby('Brand_Name')['Revenue'].sum().sort_values(ascending=False).head(10)
        fig = px.bar(brand_data, title="Top 10 Brands by Revenue", color=brand_data.values, color_continuous_scale='Plasma')
        st.plotly_chart(fig, use_container_width=True)

# Time Series
st.subheader("📈 Revenue Trends")
if 'Date' in df.columns and 'Revenue' in df.columns:
    daily_data = df.groupby('Date')['Revenue'].sum().reset_index()
    fig = px.line(daily_data, x='Date', y='Revenue', title="Daily Revenue Trend", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# Row 3
col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Products")
    if 'Product_Name' in df.columns and 'Revenue' in df.columns:
        product_data = df.groupby('Product_Name')['Revenue'].sum().sort_values(ascending=False).head(10)
        fig = px.bar(product_data, title="Top Products by Revenue", color=product_data.values, color_continuous_scale='Inferno')
        st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Revenue by City")
    if 'City' in df.columns and 'Revenue' in df.columns:
        city_data = df.groupby('City')['Revenue'].sum().sort_values(ascending=False).head(10)
        fig = px.bar(city_data, title="Top Cities by Revenue", color=city_data.values, color_continuous_scale='Cividis')
        st.plotly_chart(fig, use_container_width=True)

# Row 4
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Ratings Distribution")
    if 'Ratings' in df.columns:
        rating_data = df['Ratings'].value_counts().sort_index()
        fig = px.bar(rating_data, title="Ratings Distribution")
        st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Size Distribution")
    if 'Size' in df.columns:
        size_data = df['Size'].value_counts().head(10)
        fig = px.pie(size_data, title="Top Sizes", values=size_data.values, names=size_data.index)
        st.plotly_chart(fig, use_container_width=True)

with col3:
    st.subheader("Discount Distribution")
    if 'Discount%' in df.columns:
        discount_data = df['Discount%'].value_counts().sort_index()
        fig = px.bar(discount_data, title="Discount Distribution")
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption(f"📊 Dashboard updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
st.caption("🛍️ Myntra Analytics Dashboard | Made with ❤️ using Streamlit")
"""

# Save the file
with open('app.py', 'w') as f:
    f.write(app_code)

print("✅ Complete app.py created!")
