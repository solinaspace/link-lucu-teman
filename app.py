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
    st.header("Kamu ketahuan lagi santai-sandaran ya! 😂")
    st.subheader("Ayo balik kerjain kerjaannya deh, jangan main HP mulu! Hahaha 🤪")
    
    # Menggunakan gambar kucing tidur yang super stabil
    st.image("https://unsplash.com", caption="Ekspresi kamu pas buka link ini")

