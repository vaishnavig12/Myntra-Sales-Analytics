import streamlit as st 
import pandas as pd 
import plotly.express as px 
st.set_page_config(layout="wide") 
st.title("??? Myntra Analytics Dashboard") 
df = pd.DataFrame({'Category': ['Men', 'Women', 'Kids'], 'Revenue': [100000, 80000, 40000]}) 
col1, col2, col3 = st.columns(3) 
col1.metric("?? Revenue", f"?{df['Revenue'].sum():,}") 
col2.metric("?? Orders", "1000") 
col3.metric("? Rating", "4.2") 
fig = px.bar(df, x='Category', y='Revenue') 
st.plotly_chart(fig) 
st.success("? Dashboard is live!") 
