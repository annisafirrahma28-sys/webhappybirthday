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
    .stApp {{
        background: linear-gradient(0deg, #fbcfe8 0%, #e0e7ff 50%, #fde68a 100%);
    }}
    .glass-card {{
        background: rgba(255, 255, 255, 0.45);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
        backdrop-filter: blur(8.5px);
        -webkit-backdrop-filter: blur(8.5px);
        border-radius: 25px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        padding: 30px;
        text-align: center;
        margin-bottom: 25px;
    }}
    .mega-title {{
        font-family: 'Fredoka', sans-serif !important ;
        font-size: 32px !important;
        font-weight: 700;
        color: #ff95b0;
        text-align: center;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.15);
        margin-top: 10px;
        margin-bottom: 10px;
    }}
    .mega-text {{
        font-family: 'Playfair Display', sans-serif;
        font-size: 20px !important;
        color: #292929;
        font-weight: 500;
        text-align: center;
        line-height: 1.75;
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
    st.markdown("<h3 style='text-align: center; color: #333333; font-family: Fredoka, sans-serif;'>Isi nama sendiri. Jangan manja, udah 17 tahun juga.</h3>", unsafe_allow_html=True)

    with st.form("form_mutia"):
        nama = st.text_input("Nama", placeholder="Ketik nama sendiri, jangan nama orang lain", label_visibility="collapsed")
        masuk = st.form_submit_button("Masuk", use_container_width=True)

        if masuk:
            if nama.strip().lower() == "mutia r.a":
                st.session_state.salah_nama = 0
                st.session_state.tahap = "tanya"
                st.rerun()
            else:
                st.session_state.salah_nama += 1
                st.rerun()

    s = st.session_state.salah_nama
    if s > 0:
        # 8 omelan bertahap + looping pakai sisa bagi (s - 1) % 8 kalau lebih dari 8 kali
        level_salah = ((s - 1) % 8) + 1
        if level_salah == 1:
            st.error("BAGUS! nama sendiri aja lupa")
        elif level_salah == 2:
            st.warning(f"Salah ke-{s}: Hebat! masih salah")
        elif level_salah == 3:
            st.error(f"Salah ke-{s}: Udah 3 kali dan masih salah, gua ga yakin ini temen gua yang buka")
        elif level_salah == 4:
            st.warning(f"Salah ke-{s}: YA ALLAH NAMA SENDIRI LOH!!")
        elif level_salah == 5:
            st.error(f"Salah ke-{s}: Gua ragu ini temen gua apa bukan yang bukan")
        elif level_salah == 6:
            st.warning(f"Salah ke-{s}: Coba lu inget inget deh nama lu kalo di nametag apaan")
        elif level_salah == 7:
            st.error(f"Salah ke-{s}: YA ALLAH, NAMA LU LOH! NAMA LU!BUKA LAGI BAJU SEKOLAH LU!")
        elif level_salah == 8:
            st.warning(f"Salah ke-{s}: Aduh capek gua monyet udah lah gajadi aja")
            
# 2. HALAMAN PERTANYAAN UTAMA
elif st.session_state.tahap == "tanya":
    st.markdown('<div class="animate__animated animate__fadeInDown mega-title">👑 sweet seventeen 👑</div>', unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnFhajA5ZHZtbTA3MDc4eGp2NnEyYnRheGw5eWVhOTVscjBiY2JrbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/OqKrj1ARvDxne2oqFT/giphy.gif", use_container_width=True)
    st.markdown('<p class="mega-text">Denger-denger pacarnyah furuya rei ulang tahun <br><b>you kan? ap bukan?</b></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    lebar_iya = 1 + (st.session_state.hitung * 0.6)
    lebar_nggak = max(1 - (st.session_state.hitung * 0.15), 0.15)
    col1, col2 = st.columns([lebar_iya, lebar_nggak])

    with col1:
        teks_iya = "Iya"
        if st.session_state.hitung >= 2:
            teks_iya = "Iya, Ngaku deh!"
        if st.session_state.hitung >= 3:
            teks_iya = "IYA KOK, UDAH PENCET AJA!"
        if st.session_state.hitung >= 4:
            teks_iya = "PENCET INI ATAU GUE NGAMBEK! 🔥"
        if st.session_state.hitung >= 5:
            teks_iya = "PENCET INI GAK!!!!"
        if st.session_state.hitung >= 4:
            teks_iya = "PENCET YANG INI WOY MONKEY!!"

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
            st.warning(f"Masa sih salah? lu jgn meragukan gw!")
        elif pesan_loop == 2:
            st.error(f"SYIT! JGN MERAGUKAN INGATAN GW! INGAT KOK GW 7 DESEMBER")
        elif pesan_loop == 3:
            st.error(f"WOY MONYET! Ngaku aja napa!")
        elif pesan_loop == 4:
            st.info(f"Tombol 'Nggak'-nya makin ciut tuh! Pencet 'Iya' yang raksasa!")
        elif pesan_loop == 5:
            st.info(f"PENCET TOMBOL SEBELAH GAK!?")
        else:
            st.warning(f"Ngeyel mulu!")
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
    HHHH nyampe jg sampai sini hhhhhh capek gw monkey
    Happy Birthday ya my dearest beloved best friend..
    sumoah gw effort loh ya buat nyah asli, yh walau kaga bagus bagus amat anjir karna ilmu gw yg terbatas :V
    wohooo finally akhirnya lu udh 17 tahun ya astagaa, anjrit ini kah rasanya seperti melihat anak gw tumbuh besar huhuhuhu
    😭😭😭noo anak gwww udah gedee. gw jdi teringat saat lu pertama kali bisa jalan pake kaki huhuhu perasaan bru kemarin lho 😭😭😭🥺
    gw jg teringat saat pertama kali lu bisa makan nasi dan masuk sekolah pertama kali huhu😭 dunia cepat sekali ya dik😭😭😭😭
    OMG im lucky to meet you dah asli. Mungkin you lah alasan gw lahir ke bumi. pas dikasih 77 pertanyaan terselip pertanyaan 
    ''Apakah kamu mau lahir ke bumi? disana ada Tiara'' gw be like ''Lho ya boleh lha wong ditawari'' :vvVVvV SORRYY FREAK BGT YYHHHH wkekekek maaf ✨<br><br>
    <span style="font-size: 22px; color: #ff3366;"><b>🎁 Pertanyaan Terakhir: Kapan nih kita bertemu lagih? Ditunggu undangannya ya! 🍕🍰</b></span>
    </p>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Kembali ke awal", use_container_width=True):
        st.session_state.tahap = "nama"
        st.session_state.hitung = 0
        st.session_state.salah_nama = False
        st.rerun()
