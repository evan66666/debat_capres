import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from logic_engine import pilih_topik

# Load API key dari .env
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Konfigurasi halaman
st.set_page_config(page_title="Chatbot Debat Capres")

# Styling tombol biar kelihatan lebih nyata
st.markdown("""
    <style>
    div.stButton > button {
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        border: none;
        cursor: pointer;
        transition: background-color 0.2s;
    }
    div.stButton > button:hover {
        background-color: #45a049;
    }
    div.stForm > div > button {
        background-color: #2196F3;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        border: none;
        cursor: pointer;
        transition: background-color 0.2s;
    }
    div.stForm > div > button:hover {
        background-color: #1976D2;
    }
    </style>
""", unsafe_allow_html=True)

st.title("Chatbot Debat Capres")
st.write("Bot akan memberi topik acak, lalu kamu pilih posisi, dan berdebat melawan AI.")

# Inisialisasi session state
if "topik" not in st.session_state:
    st.session_state.topik = None
if "posisi" not in st.session_state:
    st.session_state.posisi = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Tombol untuk dapatkan topik debat
if st.button("Dapatkan Topik Debat"):
    st.session_state.topik = pilih_topik()
    st.session_state.posisi = None
    st.session_state.chat_history = []

# Tampilkan topik
if st.session_state.topik:
    st.subheader(f"Topik Debat: {st.session_state.topik}")

    # Pilih posisi
    if not st.session_state.posisi:
        st.session_state.posisi = st.radio("Pilih posisi Anda:", ["pro", "kontra"])
        st.info(f"Anda memilih posisi: {st.session_state.posisi.upper()}")

    # Form untuk kirim argumen (sekali klik langsung kirim)
    with st.form("form_argumen", clear_on_submit=True):
        user_input = st.text_input("Argumen Anda:")
        kirim = st.form_submit_button("Kirim Argumen")

    if kirim and user_input:
        # Tentukan posisi bot (lawan)
        posisi_bot = "pro" if st.session_state.posisi == "kontra" else "kontra"

        # Buat prompt untuk AI
        prompt = f"""
Anda adalah lawan debat yang sangat pintar.
Topik: "{st.session_state.topik}"
Posisi Anda: {posisi_bot.upper()}
Tugas: Balas argumen lawan dengan logika yang kuat, analisis kritis, dan gaya debat yang meyakinkan.
Batas: Jawaban singkat, maksimal 5 kalimat.
Argumen lawan: "{user_input}"
Balasan:
"""

        # Panggil Gemini API
        try:
            model = genai.GenerativeModel(
                "gemini-1.5-flash",
                generation_config={
                    "temperature": 0.7,
                    "max_output_tokens": 150
                }
            )
            response = model.generate_content(prompt)
            jawaban = response.text.strip()
        except Exception as e:
            jawaban = f"Terjadi error saat memanggil API: {e}"

        # Simpan riwayat chat
        st.session_state.chat_history.append(("Anda", user_input))
        st.session_state.chat_history.append(("Bot", jawaban))

# Tampilkan percakapan (terbaru di atas)
for role, text in reversed(st.session_state.chat_history):
    st.markdown(f"**{role}:** {text}")
