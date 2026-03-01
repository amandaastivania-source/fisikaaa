import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ======================================================
# SETTING HALAMAN
# ======================================================
st.set_page_config(
    page_title="Dashboard Hasil Belajar",
    layout="wide"
)

st.title("📊 Dashboard Analisis Hasil Belajar Siswa")

# ======================================================
# UPLOAD FILE
# ======================================================
file = st.file_uploader("Upload file Excel hasil belajar", type=["xlsx"])

if file is not None:

    # =============================
    # BACA DATA
    # =============================
    df = pd.read_excel(file)

    st.subheader("Preview Data")
    st.dataframe(df.head())

    # =============================
    # AMBIL HANYA KOLOM ANGKA (SOAL)
    # =============================
    numeric_df = df.select_dtypes(include=np.number)

    if numeric_df.empty:
        st.error("Tidak ditemukan kolom angka (nilai soal).")
        st.stop()

    # =============================
    # HITUNG NILAI TOTAL
    # =============================
    df["Total_Nilai"] = numeric_df.sum(axis=1)

    jumlah_siswa = len(df)
    rata_nilai = df["Total_Nilai"].mean()
    nilai_max = df["Total_Nilai"].max()

    # =============================
    # KPI
    # =============================
    st.header("1️⃣ Statistik Utama")

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Siswa", jumlah_siswa)
    col2.metric("Rata-rata Nilai", f"{rata_nilai:.2f}")
    col3.metric("Nilai Tertinggi", nilai_max)

    # =============================
    # DISTRIBUSI NILAI
    # =============================
    st.header("2️⃣ Distribusi Nilai")

    fig1, ax1 = plt.subplots()
    ax1.hist(df["Total_Nilai"], bins=10)
    ax1.set_title("Distribusi Nilai Siswa")
    ax1.set_xlabel("Nilai")
    ax1.set_ylabel("Jumlah")

    st.pyplot(fig1)

    # =============================
    # KATEGORI NILAI
    # =============================
    st.header("3️⃣ Kategori Hasil Belajar")

    def kategori(nilai):
        if nilai >= 75:
            return "Tinggi"
        elif nilai >= 60:
            return "Sedang"
        else:
            return "Rendah"

    df["Kategori"] = df["Total_Nilai"].apply(kategori)

    kategori_count = df["Kategori"].value_counts()

    fig2, ax2 = plt.subplots()
    kategori_count.plot(kind="bar", ax=ax2)
    ax2.set_title("Kategori Hasil Belajar")

    st.pyplot(fig2)

    # =============================
    # ANALISIS BUTIR SOAL
    # =============================
    st.header("4️⃣ Analisis Tiap Soal")

    rata_soal = numeric_df.mean()

    fig3, ax3 = plt.subplots()
    rata_soal.plot(marker="o", ax=ax3)
    ax3.set_title("Rata-rata Skor Tiap Soal")
    ax3.set_ylabel("Skor")

    st.pyplot(fig3)

    # =============================
    # KATEGORI KESULITAN SOAL
    # =============================
    def kategori_soal(x):
        if x >= 0.75 * numeric_df.max().max():
            return "Mudah"
        elif x >= 0.5 * numeric_df.max().max():
            return "Sedang"
        else:
            return "Sulit"

    analisis = pd.DataFrame({
        "Rata-rata": rata_soal,
        "Kategori": rata_soal.apply(kategori_soal)
    })

    st.subheader("Kategori Kesulitan Soal")
    st.dataframe(analisis)

    # =============================
    # RANKING SOAL
    # =============================
    st.header("5️⃣ Ranking Soal")

    ranking = rata_soal.sort_values(ascending=False)

    fig4, ax4 = plt.subplots()
    ranking.plot(kind="bar", ax=ax4)
    ax4.set_title("Ranking Soal")

    st.pyplot(fig4)

    st.success("Dashboard berhasil dijalankan ✅")

else:
    st.info("Silakan upload file Excel terlebih dahulu.")