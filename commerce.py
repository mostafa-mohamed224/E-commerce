
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(layout="wide", page_title = 'Simple DashBoard')

html_title = """<h1 style="color:red;text-align:center;"> This is a centered title </h1>"""
st.markdown(html_title,unsafe_allow_html=True)

df = pd.read_csv('ecommerce_cleaned.csv',index_col=0)
st.dataframe(df.head(10))
# st.sidebar.write("# Pages")

st.selectbox("columns",['a','b','c'])

page = st.sidebar.radio("Pages",['UniVariate','Bi-Variate','Multi-Variate'])

if page == 'UniVariate':
    for col in df.columns:
        st.plotly_chart(px.histogram(df, x= col, title= f'Histogram of {col}'))
elif page == 'Bi-Variate':
    X = st.selectbox('X',df.columns)
    Y = st.selectbox('Y',df.columns)
    chart = st.selectbox("Chart",['scatter','line','box'])
    if chart == 'scatter':
        st.plotly_chart(px.scatter(df, x= X, y= Y, title= f'Scatter plot of {X} and {Y}'))
    elif chart == 'line':
        st.plotly_chart(px.line(df.sort_values(by='order_date'), x= X, y= Y, title= f'Line plot of {X} and {Y}'))
    elif chart == 'box':
        st.plotly_chart(px.box(df, x= X, y= Y, title= f'Box plot of {X} and {Y}'))
elif page == 'Multi-Variate':
    st.subheader("is there any correlation between numeric columns ?")
    st.plotly_chart(px.imshow(df.corr(numeric_only= True).round(2), text_auto= True, title= 'First Correlation Matrix'))

    st.subheader("what is the distribution of revenue each month per product type?")
    st.plotly_chart(px.box(df, x= 'month', y= 'total_price', color= 'product_type'))
