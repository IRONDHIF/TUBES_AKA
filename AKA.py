import streamlit as st
import time

st.set_page_config(page_title="Analisis Kompleksitas Pencarian Teks", layout="centered")

st.title("Analisis Kompleksitas Algoritma Pencarian Teks")
st.write("Perbandingan metode **Iteratif** dan **Rekursif** beserta waktu eksekusinya.")

# ----------------------
# Fungsi Pencarian
# ----------------------

def search_iterative(text, cari):
    posisi = []
    n = len(text) 
    m = len(cari) 
    for i in range(n): 
        if text[i:i+m] == cari:
            posisi.append(i)
    return posisi


def search_recursive(text, cari, index=0, posisi=None):
    if posisi is None:
        posisi = []
    
    if index > len(text) :
        return posisi
    
    if text[index:index+len(cari)] == cari:
        posisi.append(index)
    
    return search_recursive(text, cari, index + 1, posisi)

# ----------------------
# UI Input
# ----------------------

text = st.text_area("Masukkan teks utama", height=150)
cari = st.text_input("Masukkan teks yang dicari")

if st.button("Cari Teks"):
    if text == "" or cari == "":
        st.warning("Teks utama dan teks yang dicari tidak boleh kosong")
    else:
        # Iteratif
        start_iter = time.perf_counter()
        result_iter = search_iterative(text, cari)
        end_iter = time.perf_counter()
        time_iter = end_iter - start_iter

        # Rekursif
        start_rec = time.perf_counter()
        result_rec = search_recursive(text, cari)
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
            - **Kompleksitas Waktu Iteratif**: O(n)
            - **Kompleksitas Waktu Rekursif**: O(n x m)
            - Metode rekursif memiliki overhead pemanggilan fungsi sehingga biasanya lebih lambat.
            """
        )
