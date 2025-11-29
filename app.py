import streamlit as st

st.title("テストアプリへようこそ！")
st.write("これは私の初めてのWebアプリです。")

# ボタンを配置
if st.button("ここを押してね"):
    st.balloons()  # 風船が飛ぶエフェクト
    st.write("おめでとう！動きました！")