# 🏠 KosKita Analytics Dashboard

Dashboard interaktif berbasis **Streamlit** untuk menganalisis data properti kos (kosan) di berbagai kota. Dashboard ini membantu mengeksplorasi hubungan antara harga, fasilitas, dan kepuasan penghuni.

## Link URL Publik
https://g6geyxmrjddsmgdsahvzg3.streamlit.app/

## 📊 Isi Dashboard

### Filter
- **Filter Wilayah (Kota):** memilih satu atau beberapa kota untuk difokuskan dalam analisis.

### Metrik Utama
- Total listing kos
- Rata-rata harga per bulan
- Rata-rata rating penghuni
- Rata-rata kecepatan WiFi

### Tab Analisis
1. **📍 Analisis Regional** — peringkat rata-rata rating kepuasan penghuni per kota.
2. **💰 Harga & WiFi** — perbandingan rata-rata rating berdasarkan kategori harga, serta kecepatan WiFi berdasarkan kategori harga.
3. **🛏️ Fasilitas & Tipe** — pengaruh luas kamar (dikelompokkan menjadi Kecil, Standar, Luas, Sangat Luas berdasarkan kuartil) terhadap rating, serta rata-rata harga berdasarkan tipe penghuni.

### 💡 Business Insight
Analisis menemukan fenomena **"The Expectation Gap"**: kos kategori Murah justru cenderung mendapat rating lebih tinggi, sedangkan kos kategori Mahal ("Sultan") memiliki rata-rata rating lebih rendah. Penyebabnya diduga karena:
1. Ekspektasi penghuni segmen premium jauh lebih tinggi terhadap kualitas layanan.
2. Penghuni segmen budget lebih toleran selama kebutuhan dasar terpenuhi.
3. Luas kamar tidak berkorelasi positif dengan rating jika tidak dibarengi kualitas layanan dan maintenance.

Insight ini disertai rekomendasi bisnis untuk masing-masing segmen (premium dan budget).

## 🗂️ Data
Dataset: [`kosan_clean.csv`](kosan_clean.csv) — berisi data listing kos dengan kolom seperti `kota`, `harga_per_bulan`, `rating_penghuni`, `wifi_speed_mbps`, `luas_kamar`, `kategori_harga`, dan `tipe_penghuni`.

## 🚀 Menjalankan secara Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🌐 Live Demo
Dashboard ini dideploy melalui [Streamlit Community Cloud](https://streamlit.io/cloud).
