import streamlit as st

# Tampilan utama
st.set_page_config(page_title="Web Fairuz", page_icon="💻")

st.title("whatsap meen Ini Web Fairuz 🚀")
st.header("ngets doang ini cuk")

st.write("Website ini dibuat murni pakai Python.")

# Fitur interaktif sederhana
nama = st.text_input("Masukan namamu di sini:")
if nama:
    st.success(f"Selamat datang di websitoku, {nama}!")

if st.button("Klik untuk Selebrasi"):
    st.balloons()