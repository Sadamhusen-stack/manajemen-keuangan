import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700&display=swap');

.block-container { max-width: 1100px; padding-top: 4rem; }

/* Blok saldo: pusat perhatian halaman */
.utama { background: #10233F; color: #FFFFFF; border-radius: 20px; padding: 2rem; }
.utama span { color: #AFC0DA; }
.utama .atas { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: end; gap: 1.5rem; }
.utama strong {
    display: block;
    font-family: 'Bricolage Grotesque', sans-serif;
    font-size: clamp(2.5rem, 7vw, 5rem);
    line-height: 1.1;
}
.rinci { display: flex; gap: 2.5rem; }
.rinci b { display: block; font-size: 1.4rem; }

/* Meteran pemakaian uang, terisi saat halaman dibuka */
.meter { height: 10px; background: #E7ECF3; border-radius: 10px; overflow: hidden; }
.meter i { display: block; height: 100%; background: #E8604C; animation: isi 0.9s ease-out; }
.utama .meter { height: 18px; margin: 1.5rem 0 0.5rem; background: #2A4266; }
.utama.aman .meter i { background: #4FD1A1; }
@keyframes isi { from { width: 0; } }
@media (prefers-reduced-motion: reduce) { .meter i { animation: none; } }

/* Panel */
.st-key-panel_grafik, .st-key-panel_kategori, .st-key-panel_riwayat, [data-testid="stForm"] {
    background: #FFFFFF;
    border-radius: 20px;
    border: 1px solid #E3E9F1;
    padding: 1.5rem;
}
.kategori { margin-bottom: 1rem; }
.kategori div:first-child, .baris { display: flex; justify-content: space-between; gap: 1rem; }
.baris { align-items: center; padding: 0.7rem 0; border-bottom: 1px solid #E3E9F1; }
.baris small { display: block; color: #7A8699; }
.baris b { white-space: nowrap; }
.masuk { color: #1F9D6B; }
.keluar { color: #D2493A; }

/* Tombol hapus */
.st-key-hapus button { border-color: #D2493A; color: #D2493A; }
</style>
"""


def terapkan_tema():
    """Pasang CSS. Panggil di awal setiap halaman."""
    st.markdown(CSS, unsafe_allow_html=True)