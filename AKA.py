import streamlit as st
import time

st.set_page_config(page_title="Analisis Kompleksitas Pencarian Teks", layout="centered")

st.title("Analisis Kompleksitas Algoritma Pencarian Teks")
st.write("Perbandingan metode **Iteratif** dan **Rekursif** beserta waktu eksekusinya.")

# ----------------------
# Fungsi Pencarian
# ----------------------

def search_iterative(text, pattern):
    positions = []
    n = len(text)
    m = len(pattern)
    for i in range(n - m + 1):
        if text[i:i+m] == pattern:
            positions.append(i)
    return positions


def search_recursive(text, pattern, index=0, positions=None):
    if positions is None:
        positions = []
    
    if index > len(text) - len(pattern):
        return positions
    
    if text[index:index+len(pattern)] == pattern:
        positions.append(index)
    
    return search_recursive(text, pattern, index + 1, positions)

# ----------------------
# UI Input
# ----------------------

text = st.text_area("Masukkan teks utama", height=150)
pattern = st.text_input("Masukkan teks yang dicari")

if st.button("Cari Teks"):
    if text == "" or pattern == "":
        st.warning("Teks utama dan teks yang dicari tidak boleh kosong")
    else:
        # Iteratif
        start_iter = time.perf_counter()
        result_iter = search_iterative(text, pattern)
        end_iter = time.perf_counter()
        time_iter = end_iter - start_iter

        # Rekursif
        start_rec = time.perf_counter()
        result_rec = search_recursive(text, pattern)
        end_rec = time.perf_counter()
        time_rec = end_rec - start_rec

        # Output
        st.subheader("Hasil Pencarian")
        st.write("**Metode Iteratif**")
        st.write(f"Posisi ditemukan: {result_iter}")
        st.write(f"Waktu eksekusi: {time_iter:.8f} detik")

        st.write("**Metode Rekursif**")
        st.write(f"Posisi ditemukan: {result_rec}")
        st.write(f"Waktu eksekusi: {time_rec:.8f} detik")

        st.subheader("Analisis Kompleksitas")
        st.markdown(
            """
            - **Kompleksitas Waktu Iteratif**: O(n × m)
            - **Kompleksitas Waktu Rekursif**: O(n × m)
            - Metode rekursif memiliki overhead pemanggilan fungsi sehingga biasanya lebih lambat.
            """
        )

st.markdown("---")
st.caption("Projek sederhana Streamlit – Analisis Algoritma Pencarian Teks")
