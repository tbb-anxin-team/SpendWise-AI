import streamlit as st
import pandas as pd

st.set_page_config(page_title="花得有數 SpendWise AI", page_icon="💰")
st.title("💰 花得有數 SpendWise AI")
st.write("網站測試啟動成功！")

if "records" not in st.session_state:
    st.session_state.records = [
        {"類別": "收入", "項目": "生活費", "金額": 6000},
        {"類別": "支出", "項目": "餐飲", "金額": 120},
    ]

with st.form("add"):
    rec_type = st.selectbox("類型", ["收入", "支出"])
    item = st.text_input("項目", "餐飲")
    amount = st.number_input("金額", min_value=1, value=100)
    if st.form_submit_button("新增"):
        st.session_state.records.append({"類別": rec_type, "項目": item, "金額": amount})
        st.rerun()

st.dataframe(pd.DataFrame(st.session_state.records), use_container_width=True)
