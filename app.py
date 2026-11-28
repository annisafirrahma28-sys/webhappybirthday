import streamlit as st

st.set_page_config(
    page_title="Happy Birthday BSF! 🎂🎉",
    page_icon="👑",
    layout="centered"
)

if "tahap" not in st.session_state:
    st.session_state.tahap = "nama"
if "hitung" not in st.session_state:
    st.session_state.hitung = 0
if "salah_nama" not in st.session_state:
    st.session_state.salah_nama = False

hitung_klik = st.session_state.hitung
font_size_iya = 18 + (hitung_klik * 6)
padding_iya = 10 + (hitung_klik * 8)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fbcfe8 0%, #e0e7ff 50%, #fde68a 100%);
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.5);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.12);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 28px;
        text-align: center;
        margin-bottom: 20px;
    }
    .mega-title {
        font-family: 'Poppins', sans-serif;
        font-size: 32px !important;
        font-weight: 900;
        color: #ff3366;
        text-align: center;
        margin-top: 8px;
        margin-bottom: 12px;
    }
    .mega-text {
        font-family: 'Inter', sans-serif;
        font-size: 19px !important;
        color: #2c2c2c;
        font-weight: 500;
        text-align: center;
        line-height: 1.75;
    }
    div[data-testid="stColumn"]:nth-of-type(2) .stButton>button {
        background-color: #ffffff !important;
        color: #666666 !important;
        border: 1px solid #cccccc !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        padding: 8px 12px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <style>
    div[data-testid="stColumn"]:nth-of-type(1) .stButton>button {{
        background-color: #ff3366 !important;
        color: white !important;
        border: none !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        font-size: {font_size_iya}px !important;
        padding: {padding_iya}px 25px !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# 1. HALAMAN DEPAN: ISI NAMA
if st.session_state.tahap == "nama":
    st.markdown("<h3 style='text-align: center; color: #333333;'>Isi nama kamu dulu</h3>", unsafe_allow_html=True)

    with st.form("form_mutia"):
        nama = st.text_input("Nama", placeholder="Ketik nama kamu...", label_visibility="collapsed")
        masuk = st.form_submit_button("Masuk", use_container_width=True)

        if masuk:
            if nama.strip().lower() == "mutia":
                st.session_state.salah_nama = False
                st.session_state.tahap = "tanya"
                st.rerun()
            else:
                st.session_state.salah_nama = True
                st.rerun()

    if st.session_state.salah_nama:
        st.error("BAGUS! nama sendiri aja lupa")

# 2. HALAMAN PERTANYAAN UTAMA
elif st.session_state.tahap == "tanya":
    st.markdown('<div class="mega-title">👑 sweet seventeen 👑</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(
        '<p class="mega-text">Denger-denger hari ini ada yang jatah umurnya berkurang nih... <br><b>Kamu yang ulang tahun hari ini kan? 👀</b></p>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    lebar_iya = 1 + (st.session_state.hitung * 0.6)
    lebar_nggak = max(1 - (st.session_state.hitung * 0.15), 0.15)
    col1, col2 = st.columns([lebar_iya, lebar_nggak])

    with col1:
        teks_iya = "Iya"
        if st.session_state.hitung >= 2:
            teks_iya = "Iya, Ngaku deh! 😭"
        if st.session_state.hitung >= 4:
            teks_iya = "IYA KOK, UDAH PENCET AJA! 🫵"
        if st.session_state.hitung >= 6:
            teks_iya = "PENCET INI ATAU GUE NGAMBEK! 🔥"

        if st.button(teks_iya, use_container_width=True):
            st.session_state.tahap = "ucapan"
            st.rerun()

    with col2:
        if st.button("Nggak", use_container_width=True):
            st.session_state.hitung += 1
            st.rerun()

    if st.session_state.hitung > 0:
        h = st.session_state.hitung
        pesan_loop = h % 6
        if pesan_loop == 1:
            st.warning(f"Klik ke-{h}: Masa sih salah? lu jgn meragukan gw! 🧐")
        elif pesan_loop == 2:
            st.error(f"Klik ke-{h}: SYIT! JGN MERAGUKAN INGATAN GW! INGAT KOK GW 7 DESEMBER 😤")
        elif pesan_loop == 3:
            st.error(f"Klik ke-{h}: WOY MONYET! Ngaku aja napa! 🐒")
        elif pesan_loop == 4:
            st.info(f"Klik ke-{h}: Tombol 'Nggak'-nya makin ciut tuh di pojok! Pencet 'Iya' yang raksasa! 💻😭")
        elif pesan_loop == 5:
            st.info(f"Klik ke-{h}: PENCET TOMBOL SEBELAH GAK!? Tombol 'Nggak' hampir tak terlihat! 🫵🔥")
        else:
            st.warning(f"Klik ke-{h}: Ngeyel mulu! Tombol 'Nggak'-nya udah mau ilang, mending ngaku! 🤣💀")

# 3. HALAMAN UCAPAN
else:
    st.balloons()
    st.snow()

    st.markdown('<div class="mega-title">✨ HAPPY BIRTHDAY, PENDEK! ✨</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(
        """
        <p class="mega-text">
        🎂 <b>Happy Birthday, Bsf! 🥳🎈</b> 🎂<br><br>
        Happy Birthday my dearest beloved best friend. 17 tahun astagaa, BUAT KTP WOY!! tapi gausah buru buru buat KTP nya sih, 
        nanti kamu tersadar kalau kamu ini WNI wkekekekek. Wish you all the best yahh kekasih Furuya Rei!! 
        OMG im lucky to meet you dah asli. Mungkin you lah alasan gw lahir ke bumi. pas dikasih 77 pertanyaan terselip pertanyaan 
        ''Apakah kamu mau lahir ke bumi? disana ada Tiara'' gw be like ''Lho ya boleh wong ditawari'' :vvVVvV SORRYY FREAK BGT YYHHHH wkekekek maaf ✨<br><br>
        <span style="font-size: 22px; color: #ff3366;"><b>🎁 Pertanyaan Terakhir: Kapan nih kita bertemu lagih? Ditunggu undangannya ya! 🍕🍰</b></span>
        </p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Ulangi Kemegahan 🔄", use_container_width=True):
        st.session_state.tahap = "nama"
        st.session_state.hitung = 0
        st.session_state.salah_nama = False
        st.rerun()
