import pandas as pd
import streamlit as st

from style import terapkan_tema

terapkan_tema()
st.title("Riwayat Transaksi")

transaksi = st.session_state.get("transaksi", [])

if not transaksi:
    st.info("Belum ada data transaksi untuk ditampilkan.")
    st.stop()

df = pd.DataFrame(transaksi)

pilihan_jenis = st.selectbox("Filter Jenis", ["Semua", "Pemasukan", "Pengeluaran"])
if pilihan_jenis != "Semua":
    df_tampil = df[df["jenis"] == pilihan_jenis]
else:
    df_tampil = df

# column_config hanya mengubah judul dan format tampilan, data tetap sama
st.dataframe(
    df_tampil,
    width="stretch",
    hide_index=True,
    column_config={
        "tanggal": "Tanggal",
        "jenis": "Jenis",
        "kategori": "Kategori",
        "nominal": st.column_config.NumberColumn("Nominal (Rp)", format="localized"),
        "keterangan": "Keterangan",
    },
)

if st.container(key="hapus").button("Hapus Semua Riwayat"):
    st.session_state["transaksi"] = []
    st.rerun()