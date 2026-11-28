import streamlit as st

st.set_page_config(
    page_title="Happy Birthday BSF! 🎂🎉",
    page_icon="👑",
    layout="centered"
)

if "tahap" not in st.session_state:
    st.session_state.tahap = "nama"  # "nama" -> "tanya" -> "ucapan"
if "hitung" not in st.session_state:
    st.session_state.hitung = 0
if "salah_nama" not in st.session_state:
    st.session_state.salah_nama = False

hitung_klik = st.session_state.hitung
font_size_iya = 18 + (hitung_klik * 6)
padding_iya = 10 + (hitung_klik * 8)

st.markdown(f"""
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"/>
    <style>
    /* Background gradasi pastel bergerak pelan & smooth */
    @keyframes gradientFlow {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}

    /* Efek melayang halus untuk kartu kaca */
    @keyframes floatSoft {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
    }}
    
    .stApp {{
       background: linear-gradient(125deg, #fbcfe8, #e0e7ff, #fde68a, #f5d0fe, #bae6fd);
        background-size: 350% 350%;
        animation: gradientFlow 14s ease infinite;
    }}
    
    .glass-card {{
        background: rgba(255, 255, 255, 0.48);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.14);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 26px;
        border: 1px solid rgba(255, 255, 255, 0.35);
        padding: 30px;
        text-align: center;
        margin-bottom: 25px;
        animation: floatSoft 5s ease-in-out infinite;
        transition: box-shadow 0.4s ease, transform 0.4s ease;
    }}
    
    .glass-card:hover {{
        box-shadow: 0 14px 38px 0 rgba(255, 51, 102, 0.18);
    }}
    
    .mega-title {{
        font-family: 'Poppins', sans-serif;
        font-size: 32px !important;
        font-weight: 900;
        background: linear-gradient(90deg, #ff3366, #9333ea, #ec4899, #ff3366);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradientFlow 6s linear infinite;
        text-align: center;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.15);
        margin-top: 10px;
        margin-bottom: 10px;
    }}
    
    .mega-text {{
        font-family: 'Inter', sans-serif;
        font-size: 20px !important;
        color: #333333;
        font-weight: 500;
        text-align: center;
        line-height: 1.8;
    }}
    
    /* Transisi halus untuk semua tombol */
    .stButton>button {{
        transition: all 0.35s cubic-bezier(0.22, 1, 0.36, 1) !important;
    }}
    
    div[data-testid="stColumn"]:nth-of-type(1) .stButton>button {{
        background-color: #ff3366 !important;
        color: white !important;
        border: none !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        font-size: {font_size_iya}px !important;
        padding: {padding_iya}px 25px !important;
        transition: all 0.3s ease !important;
        animation: pulse infinite 2s;
        box-shadow: 0 4px 15px rgba(255, 51, 102, 0.4) !important;
    }}
    div[data-testid="stColumn"]:nth-of-type(1) .stButton>button:hover {{
        transform: scale(1.03) !important;
    }}
    div[data-testid="stColumn"]:nth-of-type(2) .stButton>button {{
        background-color: #ffffff !important;
        color: #777777 !important;
        border: 1px solid #cccccc !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        padding: 8px 12px !important;
        transition: all 0.3s ease !important;
        animation: pulse infinite 2s;
        box-shadow: 0 4px 15px rgba(255, 51, 102, 0.4) !important;
    }}
    div[data-testid="stColumn"]:nth-of-type(2) .stButton>button:hover {{
        transform: scale(1.03) !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# 1. HALAMAN PALING DEPAN: ISI NAMA
if st.session_state.tahap == "nama":
    st.markdown("<h3 style='text-align: center; color: #333333;'>Isi nama sendiri, jangan manja.</h3>", unsafe_allow_html=True)
    nama = st.text_input("Nama", key="input_nama_mutia", placeholder="Ketik nama lo...", label_visibility="collapsed")

    if st.button("Masuk", use_container_width=True):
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
    st.markdown('<div class="animate__animated animate__fadeInDown mega-title">👑 sweet seventeen 👑</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnFhajA5ZHZtbTA3MDc4eGp2NnEyYnRheGw5eWVhOTVscjBiY2JrbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/OqKrj1ARvDxne2oqFT/giphy.gif", use_container_width=True)
    st.markdown('<p class="mega-text">Denger-denger hari ini pacarnyah furuya rei ulang tahun <br><b>you kan? ap bukan?</b></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    lebar_iya = 1 + (st.session_state.hitung * 0.6)
    lebar_nggak = max(1 - (st.session_state.hitung * 0.15), 0.15)
    col1, col2 = st.columns([lebar_iya, lebar_nggak])

    with col1:
        teks_iya = "Iya"
        if st.session_state.hitung >= 2:
            teks_iya = "Iya, Ngaku deh!"
        if st.session_state.hitung >= 4:
            teks_iya = "IYA KOK, UDAH PENCET AJA!"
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
        st.markdown('<div class="animate__animated animate__shakeX">', unsafe_allow_html=True)
        pesan_loop = h % 6
        if pesan_loop == 1:
            st.warning(f"Klik ke-{h}: Masa sih salah? lu jgn meragukan gw!")
        elif pesan_loop == 2:
            st.error(f"Klik ke-{h}: SYIT! JGN MERAGUKAN INGATAN GW! INGAT KOK GW 7 DESEMBER")
        elif pesan_loop == 3:
            st.error(f"Klik ke-{h}: WOY MONYET! Ngaku aja napa!")
        elif pesan_loop == 4:
            st.info(f"Klik ke-{h}: Tombol 'Nggak'-nya makin ciut tuh di pojok! Pencet 'Iya' yang raksasa!")
        elif pesan_loop == 5:
            st.info(f"Klik ke-{h}: PENCET TOMBOL SEBELAH GAK!?")
        else:
            st.warning(f"Klik ke-{h}: Ngeyel mulu!")
        st.markdown('</div>', unsafe_allow_html=True)

# 3. HALAMAN UCAPAN
else:
    st.balloons()
    st.snow()

    st.markdown('<div class="animate__animated animate__jackInTheBox mega-title">✨ HAPPY BIRTHDAY, PENDEK! ✨</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card animate__animated animate__fadeInUp">', unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnFhajA5ZHZtbTA3MDc4eGp2NnEyYnRheGw5eWVhOTVscjBiY2JrbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/WfaHuht7D5SSNfetTf/giphy.gif", width=300)
    st.markdown("""
    <p class="mega-text">
    🎂 <b>Happy Birthday, Bsf!</b> 🎂<br><br>
    HHHH akhirnya nyampe sini jg hohoho
    Happy Birthday ya my dearest beloved best friend..
    sumoah gw effort loh ya buat nyah asli, yh walau kaga bagus bagus amat anjir karna ilmu gw yg terbatas :V
    wohooo finally akhirnya lu udh 17 tahun ya astagaa, anjrit ini kah rasanya seperti melihat anak gw tumbuh besar huhuhuhu
    😭😭😭noo anak gwww udah gedee. gw jdi teringat saat lu pertama kali bisa jalan pake kaki huhuhu perasaan bru kemarin lho 😭😭😭🥺
    gw jg teringat saat pertama kali lu bisa makan nasi dan mengantarkan lu masuk sekolah pertama kali huhu😭 dunia cepat sekali ya dik😭😭😭😭
    😹😹😹😹☝🏼semua berubah kecuali tinggi nya ☝🏼😹😹😹😹
    gw bercanda loh ya😹😹😹
    OMG im lucky to meet you dah asli. Mungkin you lah alasan gw lahir ke bumi. pas dikasih 77 pertanyaan terselip pertanyaan 
    ''Apakah kamu mau lahir ke bumi? disana ada Tiara'' gw be like ''Lho ya boleh lha wong ditawari'' :vvVVvV SORRYY FREAK BGT YYHHHH wkekekek maaf
    tapi asli lho kayaknya gitu 😹😹😹☝🏼✨<br><br>
    <span style="font-size: 22px; color: #ff3366;"><b>🎁 Pertanyaan Terakhir: Kapan nih kita bertemu lagih? Ditunggu undangannya ya!💘💘</b></span>
    </p>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Ulangi Kemegahan 🔄", use_container_width=True):
        st.session_state.tahap = "nama"
        st.session_state.hitung = 0
        st.session_state.salah_nama = False
        st.rerun()
