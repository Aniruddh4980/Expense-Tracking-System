import pandas as pd
import streamlit as st
from datetime import datetime
import requests

API_URL = 'http://127.0.0.1:8000'

def analytics_months_tab():
    response = requests.post(f'{API_URL}/analytics/months')
    response = response.json()

    df = pd.DataFrame(response)
    df.rename(columns={
        "expense_month": "",
        "month_name": "Month Name",
        "total": "Total"
    }, inplace=True)

    df_sorted = df.sort_values(by="", ascending=False)

    st.subheader("Expense Breakdown By Months")

    st.bar_chart(data=df_sorted.set_index("Month Name")['Total'], width='stretch')

    df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
    df_sorted[""] = df_sorted[""].map("{:.0f}".format)

    st.table(df_sorted.sort_index())