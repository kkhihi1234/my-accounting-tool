import streamlit as st

st.set_page_config(page_title="自動記帳工具", page_icon="💰")
st.title("💰 自動化財務追蹤系統")
st.write("這是您的自動化記帳儀表板。")

# 模擬功能
uploaded_file = st.file_uploader("上傳您的收據或帳單", type=['csv', 'pdf'])
if uploaded_file:
    st.success("檔案已讀取！")
    st.write("系統正在執行 OCR 與自動分類...")
    # 這裡未來可以放你的 Pandas 處理邏輯
    st.bar_chart({"餐飲": 300, "交通": 150, "雜貨": 200})

st.sidebar.info("版本：MVP 1.0 (本地隱私版)")
