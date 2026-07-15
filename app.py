import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Konfigurasi Halaman & Tema
st.set_page_config(page_title="KosKita Analytics", page_icon="🏠", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    .insight-box { background-color: #e8f4f8; padding: 20px; border-left: 5px solid #17a2b8; border-radius: 5px; margin-top: 20px;}
    </style>
    """, unsafe_allow_html=True)

# 2. Load Data
@st.cache_data
def load_data():
    df = pd.read_csv('kosan_clean.csv')
    return df

df = load_data()

# --- SIDEBAR FILTER ---
st.sidebar.header("🔍 Filter Dashboard")
st.sidebar.info("Gunakan filter di bawah untuk menyesuaikan analisis wilayah.")

list_kota = sorted(df['kota'].unique().tolist())
selected_kota = st.sidebar.multiselect(
    "Pilih Wilayah (Kota):",
    options=list_kota,
    default=list_kota
)

df_filtered = df[df['kota'].isin(selected_kota)]

# --- HEADER SECTION ---
st.title("🏠 Dashboard Analisis Properti KosKita")
st.markdown(f"Menampilkan analisis data untuk **{len(selected_kota)} kota** pilihan.")

# --- METRICS SECTION ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Listing", f"{len(df_filtered):,}")
with col2:
    st.metric("Avg. Harga", f"Rp {df_filtered['harga_per_bulan'].mean():,.0f}")
with col3:
    st.metric("Avg. Rating", f"{df_filtered['rating_penghuni'].mean():.2f} / 5.0")
with col4:
    st.metric("Avg. WiFi", f"{df_filtered['wifi_speed_mbps'].mean():.1f} Mbps")

st.divider()

# --- ANALYTICS TABS ---
tab1, tab2, tab3 = st.tabs(["📍 Analisis Regional", "💰 Harga & WiFi", "🛏️ Fasilitas & Tipe"])

# TAB 1: Analisis Regional
with tab1:
    st.subheader("🏆 Peringkat Kepuasan Penghuni per Kota")
    rating_kota = df_filtered.groupby('kota')['rating_penghuni'].mean().sort_values(ascending=False).reset_index()
    
    fig1, ax1 = plt.subplots(figsize=(10, 5))
    sns.barplot(data=rating_kota, x='kota', y='rating_penghuni', palette='coolwarm', ax=ax1)
    plt.xticks(rotation=30)
    plt.ylim(0, 5)
    st.pyplot(fig1)

# TAB 2: Harga & WiFi
with tab2:
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("⭐ Rating per Kategori Harga")
        rating_kat = df_filtered.groupby('kategori_harga', observed=True)['rating_penghuni'].mean().reset_index()
        fig2, ax2 = plt.subplots()
        sns.barplot(data=rating_kat, x='kategori_harga', y='rating_penghuni', palette='viridis', ax=ax2)
        st.pyplot(fig2)

    with col_b:
        st.subheader("📶 WiFi Speed vs Harga")
        wifi_kat = df_filtered.groupby('kategori_harga', observed=True)['wifi_speed_mbps'].mean().reset_index()
        fig3, ax3 = plt.subplots()
        sns.barplot(data=wifi_kat, x='kategori_harga', y='wifi_speed_mbps', palette='Blues_d', ax=ax3)
        st.pyplot(fig3)

# TAB 3: Fasilitas & Tipe
with tab3:
    col_c, col_d = st.columns(2)
    
    with col_c:
        st.subheader("📏 Pengaruh Luas Kamar ke Rating")
        
        q1 = df['luas_kamar'].quantile(0.25)
        q2 = df['luas_kamar'].median()
        q3 = df['luas_kamar'].quantile(0.75)
        max_val = df['luas_kamar'].max()
        
        bins_luas = [0, q1, q2, q3, max_val]
        labels_luas = ['Kecil', 'Standar', 'Luas', 'Sangat Luas']
        
        df_temp = df_filtered.copy()
        df_temp['kategori_luas'] = pd.cut(df_temp['luas_kamar'], bins=bins_luas, labels=labels_luas)
        rata_rating_luas = df_temp.groupby('kategori_luas', observed=True)['rating_penghuni'].mean().reset_index()
        
        fig4, ax4 = plt.subplots()
        sns.barplot(data=rata_rating_luas, x='kategori_luas', y='rating_penghuni', palette='Oranges_d', ax=ax4)
        
        for p in ax4.patches:
            height = p.get_height()
            if not pd.isna(height) and height > 0:
                ax4.annotate(f"{height:.2f}", 
                            (p.get_x() + p.get_width() / 2., height), 
                            ha='center', va='center', 
                            xytext=(0, 9), 
                            textcoords='offset points', 
                            fontsize=10, fontweight='bold')
                
        plt.ylim(0, 5)
        st.pyplot(fig4)
        st.caption(f"*Keterangan Ukuran (M²):* Kecil (<{q1}), Standar ({q1}-{q2}), Luas ({q2}-{q3}), Sangat Luas (>{q3})")

    with col_d:
        st.subheader("👥 Analisis Tipe Penghuni")
        tipe_analisis = df_filtered.groupby('tipe_penghuni', observed=True)['harga_per_bulan'].mean().reset_index()
        fig5, ax5 = plt.subplots()
        sns.barplot(data=tipe_analisis, x='tipe_penghuni', y='harga_per_bulan', palette='Set2', ax=ax5)
        st.pyplot(fig5)

# --- INSIGHT & KESIMPULAN SECTION ---
st.divider()
st.header("💡 Business Insight: Paradoks Harga vs Kepuasan")

st.markdown("""
<div class="insight-box">
    <h4 style='color: #0c5460; margin-top:0;'>Fenomena "The Expectation Gap"</h4>
    Berdasarkan analisis data pada tab <b>Harga & WiFi</b>, ditemukan sebuah paradoks menarik: <strong>Kos dengan kategori Murah justru mendominasi perolehan rating tertinggi, sedangkan kos kategori Sultan (Mahal) memiliki rata-rata rating terendah.</strong>
</div>
""", unsafe_allow_html=True)

col_ins1, col_ins2 = st.columns([1.5, 1])

with col_ins1:
    st.write("### 🔍 Mengapa Paradoks Ini Terjadi?")
    st.write("""
    1. **Ekspektasi Ekstra pada Harga Premium:** Penghuni yang membayar kos seharga Rp 4 Juta ke atas memiliki ekspektasi *hospitality* setara hotel. Fasilitas yang baik (seperti WiFi kencang & kamar luas) dianggap sebagai **kewajiban mutlak**, bukan nilai tambah. Sedikit saja masalah (misal: penanganan komplain lambat), penghuni tidak ragu memberikan bintang 1.
    2. **Toleransi Tinggi di Segmen Budget:** Penghuni kos murah (< Rp 1 Juta) memiliki ekspektasi yang jauh lebih realistis. Selama kebutuhan dasarnya terpenuhi (tempat aman dan bisa untuk tidur), mereka cenderung lebih murah hati memberikan bintang 5 sebagai bentuk apresiasi.
    3. **Faktor Luas Kamar Bukan Segalanya:** Data menunjukkan korelasi negatif antara luas kamar dan rating. Hal ini menegaskan bahwa kamar yang luas tidak akan menolong rating jika tidak dibarengi dengan pelayanan dan *maintenance* fasilitas yang mumpuni.
    """)

with col_ins2:
    st.success("""
    **🎯 Rekomendasi Bisnis:**
    
    * **Segmen Premium:** Jangan hanya menjual "Fasilitas Mewah". Investasikan fokus pada kecepatan respons komplain dan pelayanan pengelola kos (*Customer Service*).
    * **Segmen Budget:** Fokus menjaga kebersihan area komunal dan keamanan. Dua hal ini sudah cukup untuk mempertahankan rating yang tinggi di pasar ini.
    """)
