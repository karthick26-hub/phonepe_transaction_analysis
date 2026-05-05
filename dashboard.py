import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(layout="wide")
st.title("📊 PhonePe Transaction Insights")

engine = create_engine("mysql+pymysql://root:root1234@localhost/phonepe_analysis")

agg_trans = pd.read_sql("SELECT * FROM aggregated_transaction", engine)
agg_user = pd.read_sql("SELECT * FROM aggregated_user", engine)

tab1, tab2 = st.tabs(["🏠 Home", "📊 Case Studies"])
with tab1:

    st.sidebar.header("🔍 Filters")

    year = st.sidebar.selectbox("Select Year", sorted(agg_trans['year'].unique()))
    quarter = st.sidebar.selectbox("Select Quarter", sorted(agg_trans['quarter'].unique()))

    trans_filtered = agg_trans[(agg_trans['year'] == year) & (agg_trans['quarter'] == quarter)]
    user_filtered = agg_user[(agg_user['year'] == year) & (agg_user['quarter'] == quarter)]

    df = trans_filtered.groupby('state')['transaction_amount'].sum().reset_index()
    users = user_filtered.groupby('state')['registered_users'].sum().reset_index()

    df = pd.merge(df, users, on='state')

    df['state'] = df['state'].str.replace('-', ' ')
    df['state'] = df['state'].str.title()

    col1, col2 = st.columns([3,1])

    with col1:
        fig = px.choropleth(
            df,
            geojson="https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson",
            featureidkey='properties.ST_NM',
            locations='state',
            color='transaction_amount',
            color_continuous_scale='Reds',
            hover_data=['registered_users']
        )

        fig.update_geos(fitbounds="locations", visible=False)
        st.plotly_chart(fig, use_container_width=True)

    selected_state = st.selectbox("📍 Select State", df['state'].unique())

    with col2:
        st.subheader("📌 State Details")

        state_data = df[df['state'] == selected_state]

        if not state_data.empty:
            st.metric("👥 Users", f"{int(state_data['registered_users'].values[0]):,}")
            st.metric("💰 Transactions", f"{int(state_data['transaction_amount'].values[0]):,}")

with tab2:

    st.header("📊 Case Study Analysis")

    # -------------------------------
    # CASE STUDY 1
    # -------------------------------
    with st.expander("1️⃣ Decoding Transaction Dynamics on PhonePe"):

        # Chart 1
        trend = agg_trans.groupby(['year','quarter'])['transaction_amount'].sum().reset_index()
        trend['period'] = trend['year'].astype(str) + "-Q" + trend['quarter'].astype(str)

        fig1 = px.line(trend, x='period', y='transaction_amount', title="Transaction Trend")
        st.plotly_chart(fig1, use_container_width=True)

        # Chart 2
        state_perf = agg_trans.groupby('state')['transaction_amount'].sum().reset_index()
        fig2 = px.bar(state_perf.sort_values(by='transaction_amount', ascending=False).head(10),
                      x='state', y='transaction_amount', title="Top States")
        st.plotly_chart(fig2, use_container_width=True)

        # Chart 3
        category = agg_trans.groupby('transaction_type')['transaction_amount'].sum().reset_index()
        fig3 = px.pie(category, names='transaction_type', values='transaction_amount',
                      title="Transaction Category Distribution")
        st.plotly_chart(fig3, use_container_width=True)

    # -------------------------------
    # CASE STUDY 2
    # -------------------------------
    with st.expander("2️⃣ Device Dominance and User Engagement Analysis"):

        user_device = pd.read_sql("SELECT * FROM user_device", engine)

        device_usage = user_device.groupby('brand')['user_count'].sum().reset_index()

        fig4 = px.bar(device_usage.sort_values(by='user_count', ascending=False).head(10),
                      x='brand', y='user_count', title="Top Device Brands")
        st.plotly_chart(fig4, use_container_width=True)

        fig5 = px.pie(device_usage.head(5), names='brand', values='user_count',
                      title="Device Share")
        st.plotly_chart(fig5, use_container_width=True)

    # -------------------------------
    # CASE STUDY 3
    # -------------------------------
    with st.expander("3️⃣  Insurance Penetration and Growth Potential Analysis"):

        agg_ins = pd.read_sql("SELECT * FROM aggregated_insurance", engine)
        agg_ins['premium_amount'] = pd.to_numeric(agg_ins['premium_amount'], errors='coerce')

        ins_trend = agg_ins.groupby(['year','quarter'])['premium_amount'].sum().reset_index()
        ins_trend['period'] = ins_trend['year'].astype(str) + "-Q" + ins_trend['quarter'].astype(str)

        fig6 = px.line(ins_trend, x='period', y='premium_amount', title="Insurance Growth")
        st.plotly_chart(fig6, use_container_width=True)

        state_ins = agg_ins.groupby('state')['premium_amount'].sum().reset_index()
        fig7 = px.bar(state_ins.sort_values(by='premium_amount', ascending=False).head(10),
                      x='state', y='premium_amount', title="Top Insurance States")
        st.plotly_chart(fig7, use_container_width=True)

    # -------------------------------
    # CASE STUDY 4
    # -------------------------------
    with st.expander("4️⃣ Transaction Analysis Across States and Districts"):

        top_trans = pd.read_sql("SELECT * FROM top_transaction_district", engine)
        top_trans = top_trans.dropna(subset=['district'])

        top_districts = (
            top_trans.groupby('district')['transaction_amount']
            .sum()
            .reset_index()
            .sort_values(by='transaction_amount', ascending=False)
            .head(10)
        )

        fig8 = px.bar(top_districts, x='district', y='transaction_amount',
                      title="Top District Transactions")

        st.plotly_chart(fig8, use_container_width=True)

    # -------------------------------
    # CASE STUDY 5
    # -------------------------------
    with st.expander("5️⃣ Insurance Transactions Analysis"):

        top_ins = pd.read_sql("SELECT * FROM top_insurance_district", engine)

        top_states = (
            top_ins.groupby('state')['premium_amount']
            .sum()
            .reset_index()
            .sort_values(by='premium_amount', ascending=False)
            .head(10)
        )

        fig9 = px.bar(top_states, x='state', y='premium_amount',
                      title="Top Insurance States")

        st.plotly_chart(fig9, use_container_width=True)