import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
import numpy as np

st.set_page_config(page_title="MPLADS Fund Intelligence", layout="wide", page_icon="🏛️")

st.title("🏛️ MPLADS Fund Intelligence Dashboard")
st.markdown("Real-time analysis of MP Local Area Development Scheme expenditure across India")

@st.cache_data
def load_data():
    mp_summary = pd.read_csv('powerbi_mp_summary.csv')
    state_summary = pd.read_csv('powerbi_state_summary.csv')
    top_mps = pd.read_csv('powerbi_top_mps.csv')
    state_util = pd.read_csv('powerbi_state_util.csv')
    return mp_summary, state_summary, top_mps, state_util

mp_summary, state_summary, top_mps, state_util = load_data()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total MPs", mp_summary['mp_name'].nunique())
col2.metric("Total States", mp_summary['state_name'].nunique())
col3.metric("Avg Utilization", f"{mp_summary['utilization_pct'].mean():.1f}%")
col4.metric("Underutilized MPs", int(mp_summary['underutilized'].sum()))

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["State Analysis", "MP Performance", "Work Categories", "Predictions"])

with tab1:
    fig1 = px.bar(
        state_util.sort_values('avg_utilization', ascending=False),
        x='state_name', y='avg_utilization',
        title='State-wise Average Fund Utilization (%)',
        color='avg_utilization',
        color_continuous_scale='RdYlGn'
    )
    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.scatter(
        state_summary,
        x='total_allocated', y='avg_utilization',
        size='total_mps', hover_name='state_name',
        title='Allocated Amount vs Utilization by State',
        color='avg_utilization',
        color_continuous_scale='RdYlGn'
    )
    st.plotly_chart(fig2, use_container_width=True)

with tab2:
    fig3 = px.bar(
        top_mps,
        x='mp_name', y='utilization_pct',
        color='state_name',
        title='Top 10 MPs by Fund Utilization (%)'
    )
    fig3.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Search MP")
    search = st.text_input("Enter MP name or state:")
    if search:
        filtered = mp_summary[
            mp_summary['mp_name'].str.contains(search, case=False, na=False) |
            mp_summary['state_name'].str.contains(search, case=False, na=False)
        ]
        st.dataframe(filtered[['mp_name', 'state_name', 'const_name', 'tenure',
                                'utilization_pct', 'allocated_amount', 'completed_amount']])

with tab3:
    works_sample = pd.read_csv('powerbi_works.csv', nrows=50000)
    cat_dist = works_sample['category'].value_counts().reset_index()
    cat_dist.columns = ['category', 'count']
    fig4 = px.pie(cat_dist, names='category', values='count',
                  title='Work Category Distribution')
    st.plotly_chart(fig4, use_container_width=True)

    state_cat = works_sample.groupby(['state_name', 'category']).size().reset_index(name='count')
    selected_state = st.selectbox("Select State:", works_sample['state_name'].unique())
    state_data = state_cat[state_cat['state_name'] == selected_state]
    fig5 = px.bar(state_data, x='category', y='count',
                  title=f'Work Categories in {selected_state}')
    st.plotly_chart(fig5, use_container_width=True)

with tab4:
    st.subheader("Predicted vs Actual Utilization")
    pred_data = mp_summary[mp_summary['utilization_pct'] > 0]
    fig6 = px.scatter(
        pred_data,
        x='utilization_pct', y='predicted_utilization',
        hover_name='mp_name', color='state_name',
        title='Actual vs Predicted Fund Utilization'
    )
    fig6.add_shape(type='line', x0=0, y0=0, x1=100, y1=100,
                   line=dict(color='red', dash='dash'))
    st.plotly_chart(fig6, use_container_width=True)

    st.subheader("Underutilization Alerts")
    underutil = mp_summary[mp_summary['underutilized'] == True].sort_values('utilization_pct')
    st.dataframe(underutil[['mp_name', 'state_name', 'const_name',
                             'utilization_pct', 'allocated_amount']].head(20))