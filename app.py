import streamlit as st

from style import terapkan_tema

st.set_page_config(
    page_title="Manajemen Keuangan Pribadi",
    layout="wide",
)

if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []

# Menu samping dengan nama dan ikon sendiri
halaman = st.navigation(
    [
        st.Page("pages/1_Ringkasan.py", title="Dashboard", icon=":material/dashboard:", default=True),
        st.Page("pages/2_Catat_Transaksi.py", title="Catat Transaksi", icon=":material/add_card:"),
        st.Page("pages/3_Riwayat_dan_Grafik.py", title="Riwayat", icon=":material/receipt_long:"),
    ]
)

terapkan_tema()

halaman.run()