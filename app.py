import streamlit as st
import random

# 1. SETTING HALAMAN PREMIUM
st.set_page_config(
    page_title="HAPPY BIRTHDAY BSF! 🎂🎉", 
    page_icon="👑", 
    layout="centered"
)

# Ambil jumlah klik "Nggak" saat ini
hitung_klik = st.session_state.get('hitung', 0)

# Ukuran font tombol "Iya" TERUS MEMBESAR tanpa batas
font_size_iya = 18 + (hitung_klik * 6)
padding_iya = 10 + (hitung_klik * 8)

# 2. MENYUNTIKKAN ANIMATE.CSS DAN CSS DINAMIS UNTUK TOMBOL
st.markdown(f"""
    <!-- Load Animate.css untuk efek teks bergerak -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"/>
    
    <style>
    /* Background gradasi mewah dreamy pastel */
    .stApp {{
        background: linear-gradient(135deg, #fbcfe8 0%, #e0e7ff 50%, #fde68a 100%);
    }}
    
    /* Wadah utama bergaya kaca transparan mewah (Glassmorphism) */
    .glass-card {{
        background: rgba(255, 255, 255, 0.60);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 25px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        padding: 30px;
        text-align: center;
        margin-bottom: 25px;
    }}
    
    /* Judul Megah Animasi */
    .mega-title {{ 
        font-family: 'Poppins', sans-serif;
        font-size: 32px !important; 
        font-weight: 900; 
        color: #ff3366; 
        text-align: center;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.15);
        margin-top: 10px;
        margin-bottom: 5px;
    }}

    /* Subtitle Badge Rame */
    .badge-info {{
        display: inline-block;
        background: #ff3366;
        color: white;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 14px;
        margin-bottom: 15px;
        box-shadow: 0 4px 10px rgba(255,51,102,0.3);
    }}
    
    /* Teks Narasi */
    .mega-text {{ 
        font-family: 'Inter', sans-serif;
        font-size: 19px !important; 
        color: #333333;
        font-weight: 500;
        text-align: center; 
        line-height: 1.8;
    }}
    
    /* TOMBOL IYA (TERUS MEMBESAR TANPA BATAS) */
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
    
    /* TOMBOL NGGAK (MENYUSUT TERUS) */
    div[data-testid="stColumn"]:nth-of-type(2) .stButton>button {{
        background-color: #ffffff !important;
        color: #777777 !important;
        border: 1px solid #cccccc !important;
        border-radius: 50px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        padding: 8px 12px !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# 3. INITIALIZE STATE (Memori Klik & Posisi Tombol)
if 'hitung' not in st.session_state:
    st.session_state.hitung = 0
if 'selesai' not in st.session_state:
    st.session_state.selesai = False
if 'kado_pilih' not in st.session_state:
    st.session_state.kado_pilih = None
if 'posisi_acak' not in st.session_state:
    st.session_state.posisi_acak = False

# 4. LOGIKA HALAMAN UTAMA
if not st.session_state.selesai:
    st.markdown("""
        <marquee behavior="scroll" direction="left" style="background: #ff3366; color: white; font-weight: bold; padding: 6px; border-radius: 10px; margin-bottom: 15px;">
            🚨 PERHATIAN: TOMBOL NGGAK BISA KABUR! JANGAN HARAP BISA KLIK DENGAN TENANG! 🚨 WAKTUNYA HURU-HARA SWEET SEVENTEEN 👑✨
        </marquee>
    """, unsafe_allow_html=True)

    st.markdown('<div class="animate__animated animate__fadeInDown mega-title">👑 SWEET SEVENTEEN PARTY 👑</div>', unsafe_allow_html=True)
    st.markdown('<div style="text-align: center;"><span class="badge-info">🎂 SPESIAL 7 DESEMBER • WARNING: BIKIN EMOSI 🎂</span></div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card animate__animated animate__fadeIn">', unsafe_allow_html=True)
    
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExYnU1dTRneTI5ZHRkZXFlbGV5czZxY25sZ2p4MmNobnF4aGR0eDFmNyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/QsomqbDcRm9xMFxJMu/giphy.gif", use_container_width=True)
    with col_g2:
        st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExajJoNHo0OHY2bTR3azFrcWp5N3lhbjRkMGhucTNkYndmNW96eG5yayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/3oz8xAFtphMRurshu0/giphy.gif", use_container_width=True)
        
    st.markdown('<p class="mega-text">Denger-denger hari ini ada jatah umur yang berkurang drastis nih wkwk...<br><b>Jujur, kamu kan yang lagi ulang tahun hari ini? 👀✨</b></p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # --- EFEK KOLOM DINAMIS & POSISI ACAK (KABUR) ---
    lebar_iya = 1 + (st.session_state.hitung * 0.6)
    lebar_nggak = max(1 - (st.session_state.hitung * 0.15), 0.15)
    
    # Kalau posisi_acak True, posisi tombol "Iya" dan "Nggak" ditukar (acak posisi)
    if st.session_state.posisi_acak:
        kolom_kiri, kolom_kanan = st.columns([lebar_nggak, lebar_iya])
        btn_kiri = kolom_kiri.button("Nggak", use_container_width=True)
        
        teks_iya = "Iya, Aku Ulang Tahun! 🎉"
        if st.session_state.hitung >= 2:
            teks_iya = "Iya, Ngaku deh! 😭"
        if st.session_state.hitung >= 4:
            teks_iya = "IYA KOK, UDAH PENCET AJA! 🫵"
        if st.session_state.hitung >= 6:
            teks_iya = "PENCET INI ATAU GUE NGAMBEK! 🔥"
            
        btn_kanan = kolom_kanan.button(teks_iya, use_container_width=True)
        
        # Logika tombol diklik di posisi acak
        if btn_kiri:
            st.session_state.hitung += 1
            st.session_state.posisi_acak = random.choice([True, False])
            st.rerun()
        if btn_kanan:
            st.session_state.selesai = True
            st.rerun()
            
    else:
        col1, col2 = st.columns([lebar_iya, lebar_nggak])
        
        with col1:
            teks_iya = "Iya, Aku Ulang Tahun! 🎉"
            if st.session_state.hitung >= 2:
                teks_iya = "Iya, Ngaku deh! 😭"
            if st.session_state.hitung >= 4:
                teks_iya = "IYA KOK, UDAH PENCET AJA! 🫵"
            if st.session_state.hitung >= 6:
                teks_iya = "PENCET INI ATAU GUE NGAMBEK! 🔥"
                
            if st.button(teks_iya, use_container_width=True):
                st.session_state.selesai = True
                st.rerun()
                
        with col2:
            if st.button("Nggak", use_container_width=True):
                st.session_state.hitung += 1
                # Setiap kali diklik "Nggak", posisi tombolnya diacak (pindah tempat) biar kayak kabur!
                st.session_state.posisi_acak = random.choice([True, False])
                st.rerun() 

    # REAKSI MENGELAK BERPUTAR (LOOPING)
    if st.session_state.hitung > 0:
        h = st.session_state.hitung
        st.markdown('<div class="animate__animated animate__shakeX">', unsafe_allow_html=True)
        
        pesan_loop = h % 6
        
        if pesan_loop == 1:
            st.warning(f"Klik ke-{h}: Eh tombolnya kabur pindah posisi wkwk! Jangan ngeles terus! 🧐")
        elif pesan_loop == 2:
            st.error(f"Klik ke-{h}: SYIT! JGN MERAGUKAN INGATAN GW! TOMBOLNYA LARI-LARI TUH 😤")
        elif pesan_loop == 3:
            st.error(f"Klik ke-{h}: WOY MONYET! Kejar tuh tombol 'Nggak' yang suka pindah tempat! 🐒")
        elif pesan_loop == 4:
            st.info(f"Klik ke-{h}: Capek kan ngejar tombol 'Nggak' yang suka ngeles? Pencet 'Iya' aja yang raksasa! 💻😭")
        elif pesan_loop == 5:
            st.info(f"Klik ke-{h}: PENCET TOMBOL SEBELAH GAK!? Udah mau pusing kan tombolnya pindah mulu? 🫵🔥")
        else:
            st.warning(f"Klik ke-{h}: Ngeyel mulu! Tombolnya suka teleport sendiri, mending ngaku deh! 🤣💀")
            
        st.markdown('</div>', unsafe_allow_html=True)

# 5. LOGIKA HALAMAN KEJUTAN (SETELAH KLIK IYA)
else:
    st.balloons()
    st.snow()
    
    st.markdown('<div class="animate__animated animate__jackInTheBox mega-title">✨ HAPPY BIRTHDAY, PENDEK! ✨</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-card animate__animated animate__fadeInUp">', unsafe_allow_html=True)
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExajJoNHo0OHY2bTR3azFrcWp5N3lhbjRkMGhucTNkYndmNW96eG5yayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/IaGqkVQit54xT6BUDj/giphy.gif", width=300)
    st.markdown("""
    <p class="mega-text">
    🎂 <b>Happy Birthday, Bsf! 🥳🎈</b> 🎂<br><br>
    Happy Birthday my dearest beloved best friend. 17 tahun astagaa, BUAT KTP WOY!! tapi gausah buru buru buat KTP nya sih, 
    nanti kamu tersadar kalau kamu ini WNI wkekekekek. Wish you all the best yahh kekasih Furuya Rei!! 
    OMG im lucky to meet you dah asli. Mungkin you lah alasan gw lahir ke bumi. pas dikasih 77 pertanyaan terselip pertanyaan 
    ''Apakah kamu mau lahir ke bumi? disana ada Tiara'' gw be like ''Lho ya boleh wong ditawari'' :vvVVvV SORRYY FREAK BGT YYHHHH wkekekek maaf ✨<br><br>
    </p>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🎁 PILIH KADO MISTERIUSMU SEKARANG! (Pilih salah satu)")
    
    k1, k2, k3 = st.columns(3)
    with k1:
        if st.button("Kado Kotak Merah 📦", use_container_width=True):
            st.session_state.kado_pilih = "merah"
    with k2:
        if st.button("Kado Pita Biru 🎀", use_container_width=True):
            st.session_state.kado_pilih = "biru"
    with k3:
        if st.button("Kado Emas 👑", use_container_width=True):
            st.session_state.kado_pilih = "emas"
            
    if st.session_state.kado_pilih == "merah":
        st.error("🎁 **Isi Kado Merah:** Tiket gratis ditraktir seblak level neraka (syarat & ketentuan: dibayarin pakai doa doang wkwk).")
    elif st.session_state.kado_pilih == "biru":
        st.info("🎀 **Isi Kado Biru:** Halusinasi 1 jam penuh ditemenin Furuya Rei versi karton 2D. Lumayan kan wkwk!")
    elif st.session_state.kado_pilih == "emas":
        st.success("👑 **Isi Kado Emas:** Ucapan tulus dari lubuk hati terdalam: Semoga semua impian 17 tahunmu terwujud, sehat & sukses selalu bestie tercinta! ✨")

    st.markdown('</div>', unsafe_allow_html=True)
    
    if st.button("Ulangi Kemegahan Dari Awal 🔄", use_container_width=True):
        st.session_state.hitung = 0
        st.session_state.selesai = False
        st.session_state.kado_pilih = None
        st.session_state.posisi_acak = False
        st.rerun()
