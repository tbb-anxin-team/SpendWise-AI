
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="花得有數 SpendWise AI",
    page_icon="💰",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #F7FAF7;
}
h1, h2, h3 {
    color: #315B45;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

if "records" not in st.session_state:
    st.session_state.records = [
        {"類型": "收入", "類別": "生活費", "金額": 6000},
        {"類型": "支出", "類別": "飲食", "金額": 120},
        {"類型": "支出", "類別": "交通", "金額": 50}
    ]

st.sidebar.title("💰 花得有數")
st.sidebar.caption("SpendWise AI")

page = st.sidebar.radio(
    "功能選單",
    ["財務總覽", "收支記帳", "消費分析", "AI 理財助手"]
)

df = pd.DataFrame(st.session_state.records)

income = df[df["類型"] == "收入"]["金額"].sum()
expense = df[df["類型"] == "支出"]["金額"].sum()
balance = income - expense

if page == "財務總覽":
    st.title("👋 歡迎使用花得有數")
    st.write("聰明管理每一筆花費，讓每個月都過得更有數！")

    col1, col2, col3 = st.columns(3)
    col1.metric("💵 總收入", f"${income:,}")
    col2.metric("🛒 總支出", f"${expense:,}")
    col3.metric("💰 剩餘金額", f"${balance:,}")

    st.subheader("最近收支紀錄")
    st.dataframe(df, use_container_width=True, hide_index=True)

elif page == "收支記帳":
    st.title("📝 收支記帳")

    with st.form("record_form"):
        kind = st.selectbox("收支類型", ["收入", "支出"])
        category = st.selectbox(
            "類別",
            ["飲食", "交通", "娛樂", "購物", "生活費", "薪資", "其他"]
        )
        amount = st.number_input("金額", min_value=1, step=10)
        submitted = st.form_submit_button("新增紀錄")

        if submitted:
            st.session_state.records.append({
                "類型": kind,
                "類別": category,
                "金額": amount
            })
            st.success("新增成功！")
            st.rerun()

    st.dataframe(
        pd.DataFrame(st.session_state.records),
        use_container_width=True,
        hide_index=True
    )

elif page == "消費分析":
    st.title("📊 消費分析")
    expense_df = df[df["類型"] == "支出"]

    if not expense_df.empty:
        chart_data = expense_df.groupby("類別")["金額"].sum().reset_index()
        fig = px.pie(
            chart_data,
            names="類別",
            values="金額",
            title="各類別支出比例",
            hole=0.45
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("目前沒有支出紀錄。")

elif page == "AI 理財助手":
    st.title("🤖 AI 理財助手")
    st.write("讓 AI 協助你管理生活費！")

    st.info("""
    即將推出的功能：

    1. AI 消費習慣分析
    2. 月底生活費預測
    3. 個人儲蓄規劃
    4. 購買前消費模擬
    """)

    st.caption("SpendWise AI｜讓每一筆花費都更有數")

