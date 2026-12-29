from html import escape

import altair as alt
import pandas as pd
import streamlit as st

from style import terapkan_tema

terapkan_tema()

transaksi = st.session_state.get("transaksi", [])

total_masuk = sum(item["nominal"] for item in transaksi if item["jenis"] == "Pemasukan")
total_keluar = sum(item["nominal"] for item in transaksi if item["jenis"] == "Pengeluaran")
saldo = total_masuk - total_keluar


def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


# Berapa persen pemasukan yang sudah terpakai
if total_masuk:
    persen = round(total_keluar / total_masuk * 100)
    pesan = f"{persen}% pemasukan sudah terpakai"
else:
    persen = 100 if total_keluar else 0
    pesan = "Belum ada pemasukan"

status = "bahaya" if saldo < 0 else "aman"
st.markdown(
    f'<div class="utama {status}">'
    f'<div class="atas"><div><span>Sisa saldo</span><strong>{rupiah(saldo)}</strong></div>'
    f'<div class="rinci"><div><span>Masuk</span><b>{rupiah(total_masuk)}</b></div>'
    f'<div><span>Keluar</span><b>{rupiah(total_keluar)}</b></div></div></div>'
    f'<div class="meter"><i style="width:{min(persen, 100)}%"></i></div>'
    f"<span>{pesan}</span></div>",
    unsafe_allow_html=True,
)

if not transaksi:
    st.info("Belum ada transaksi.")
    st.page_link("pages/2_Catat_Transaksi.py", label="Catat transaksi pertama", icon=":material/add:")
    st.stop()

if saldo < 0:
    st.warning("Waspada, pengeluaran melebihi pemasukan.")

# Grafik area: saldo berjalan dari hari ke hari
df = pd.DataFrame(transaksi)
df["tanggal"] = pd.to_datetime(df["tanggal"])
df["arus"] = df["nominal"].where(df["jenis"] == "Pemasukan", -df["nominal"])

# Mulai sehari sebelum transaksi pertama, supaya garisnya berawal dari 0
awal = df["tanggal"].min() - pd.Timedelta(days=1)
akhir = max(df["tanggal"].max(), pd.Timestamp.today().normalize())
hari = pd.date_range(awal, akhir)
riwayat_saldo = (
    df.groupby("tanggal")["arus"].sum()
    .reindex(hari, fill_value=0)
    .cumsum()
    .rename_axis("Tanggal")
    .reset_index(name="Saldo")
)

with st.container(key="panel_grafik"):
    st.markdown("**Perkembangan saldo**")
    grafik = (
        alt.Chart(riwayat_saldo)
        .mark_area(
            line={"color": "#1C9CC4", "strokeWidth": 2.5},
            color=alt.Gradient(
                gradient="linear",
                stops=[
                    alt.GradientStop(color="#FFFFFF", offset=0),
                    alt.GradientStop(color="#A9DCEB", offset=1),
                ],
                x1=1, x2=1, y1=1, y2=0,
            ),
        )
        .encode(
            x=alt.X("Tanggal:T", title=None, axis=alt.Axis(format="%d/%m", grid=False, tickCount=8)),
            y=alt.Y("Saldo:Q", title=None, axis=alt.Axis(format="~s", tickCount=5)),
            tooltip=[
                alt.Tooltip("Tanggal:T", format="%d/%m/%Y"),
                alt.Tooltip("Saldo:Q", format=",", title="Saldo (Rp)"),
            ],
        )
        .properties(height=280)
    )
    st.altair_chart(grafik, width="stretch")

kiri, kanan = st.columns(2)

with kiri.container(key="panel_kategori"):
    st.markdown("**Uang keluar ke mana**")
    per_kategori = {}
    for item in transaksi:
        if item["jenis"] == "Pengeluaran":
            nama = item["kategori"]
            per_kategori[nama] = per_kategori.get(nama, 0) + item["nominal"]
    isi = ""
    for nama, jumlah in sorted(per_kategori.items(), key=lambda x: x[1], reverse=True):
        bagian = jumlah / total_keluar * 100
        isi += (
            f'<div class="kategori"><div><span>{nama}</span><b>{rupiah(jumlah)}</b></div>'
            f'<div class="meter"><i style="width:{bagian}%"></i></div></div>'
        )
    st.markdown(isi or "Belum ada pengeluaran.", unsafe_allow_html=True)

with kanan.container(key="panel_riwayat"):
    st.markdown("**Transaksi terakhir**")
    baris = ""
    for item in reversed(transaksi[-5:]):  # 5 input terbaru
        masuk = item["jenis"] == "Pemasukan"
        nama = item["keterangan"] if item["keterangan"] != "-" else item["kategori"]
        nama = escape(nama).replace("$", "&#36;")
        baris += (
            f'<div class="baris"><div>{nama}<small>{item["tanggal"]}</small></div>'
            f'<b class="{"masuk" if masuk else "keluar"}">'
            f'{"+" if masuk else "-"} {rupiah(item["nominal"])}</b></div>'
        )
    st.markdown(baris, unsafe_allow_html=True)
    st.page_link("pages/2_Catat_Transaksi.py", label="Tambah transaksi", icon=":material/add:")