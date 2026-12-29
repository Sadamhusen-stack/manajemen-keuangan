import streamlit as st

from style import terapkan_tema

terapkan_tema()
st.title("Catat Transaksi")

if "transaksi" not in st.session_state:
    st.session_state["transaksi"] = []

with st.form("form_transaksi", clear_on_submit=True):
    # Dua kolom agar form ringkas
    kiri, kanan = st.columns(2)
    tanggal = kiri.date_input("Tanggal")
    jenis = kanan.radio("Jenis Transaksi", ["Pemasukan", "Pengeluaran"], horizontal=True)
    kategori = kiri.selectbox(
        "Kategori",
        ["Uang Saku", "Makan", "Transport", "Hiburan", "Lainnya"],
    )
    nominal = kanan.number_input("Nominal (Rp)", min_value=0, step=5000)
    keterangan = st.text_input("Keterangan")

    simpan = st.form_submit_button("Simpan Transaksi")

if simpan:
    if nominal <= 0:
        st.error("Nominal harus lebih dari 0.")
    else:
        st.session_state["transaksi"].append(
            {
                "tanggal": str(tanggal),
                "jenis": jenis,
                "kategori": kategori,
                "nominal": int(nominal),
                "keterangan": keterangan.strip() or "-",
            }
        )
        st.success("Transaksi berhasil disimpan.")