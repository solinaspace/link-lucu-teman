import streamlit as st
import time

# Atur judul tab browser agar bikin penasaran
st.set_page_config(page_title="Ada Pesan Penting!! 🚨", page_icon="👀")

# Halaman awal
st.title("Halo, selamat sore! 👋")
st.subheader("Lagi apa tuh? 🤔")

st.write("Ada titipan pesan rahasia buat kamu di tombol bawah ini:")

# Tombol interaktif yang memicu efek kocak
if st.button("KLIK DI SINI DONG! 🚀"):
    # Memunculkan animasi balon di layar
    st.balloons()
    
    # Efek dramatis loading yang sudah diganti teksnya
    with st.spinner("Sedang mendeteksi kamu lagi ngapain..."):
        time.sleep(1.5)
        
    # Pesan lucu yang muncul setelah diklik
    st.error("WAH ⚠️ DETEKSI BERHASIL!")
    st.header("Kamu ketahuan ya lagi santai-sandaran ya! 😂")
    st.subheader("Ayo balik kerjakan kerjaanya ya, jangan main HP mulu! Hahaha 🤪")
    
    # Gambar kucing super imut dan anti-gagal
    st.image("https://unsplash.com", caption="Ekspresi kamu pas buka link ini")


