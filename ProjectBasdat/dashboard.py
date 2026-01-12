import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
from query import query1, query2, query3, query4, query5
from koneksi import db

# Baca data dari VIEW
df1 = pd.read_sql(query1, db)
df2 = pd.read_sql(query2, db)
df3 = pd.read_sql(query3, db)
df4 = pd.read_sql(query4, db)
df5 = pd.read_sql(query5, db)

st.title("Dashboard Pemesanan Tiket Konser")

tabs = st.tabs([
    "Batch 1: Ringkasan Konser",
    "Batch 2: Kategori Tiket",
    "Batch 3: User Aktif",
    "Batch 4: Metode Pembayaran",
    "Batch 5: Tren Harian"
])

with tabs[0]:
    st.header("Batch 1: Ringkasan Konser")
    df1_display = df1.copy()
    df1_display.insert(0, 'No', range(1, len(df1_display) + 1))
    st.dataframe(df1_display.set_index('No'))

    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Konser", df1["NAMA_KONSER"].nunique())
    col2.metric("Total Tiket Terjual", int(df1["JUMLAH_TICKET"].sum()))
    col3.metric("Pendapatan Total", f"Rp {df1['TOTAL_PENDAPATAN'].sum():,}")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(df1['NAMA_KONSER'], df1['JUMLAH_TICKET'], color='skyblue')
    plt.xticks(rotation=90)
    ax.set_title("Jumlah Tiket Terjual per Konser")
    ax.set_ylabel("Jumlah Tiket")
    st.pyplot(fig)

    top_tiket = df1.loc[df1['JUMLAH_TICKET'].idxmax()]
    st.success(f"Konser paling laris: **{top_tiket['NAMA_KONSER']}** ({int(top_tiket['JUMLAH_TICKET'])} tiket)")

    top_pendapatan = df1.loc[df1['TOTAL_PENDAPATAN'].idxmax()]
    st.success(f"Pendapatan tertinggi: **{top_pendapatan['NAMA_KONSER']}** (Rp {int(top_pendapatan['TOTAL_PENDAPATAN']):,})")

with tabs[1]:
    st.header("Batch 2: Distribusi Kategori Tiket")
    st.dataframe(df2)

    if 'NAMA_KATEGORI' in df2.columns and 'TOTAL_TRANSAKSI' in df2.columns:
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.pie(
            df2['TOTAL_TRANSAKSI'],
            labels=df2['NAMA_KATEGORI'],
            autopct='%1.1f%%',
            startangle=90,
            colors = cm.Set3(range(len(df2)))
        )
        ax.set_title("Distribusi Pendapatan per Kategori Tiket")
        st.pyplot(fig)
    else:
        st.warning("Kolom tidak sesuai di Query 2. Pastikan VIEW menghasilkan NAMA_KATEGORI dan TOTAL_TRANSAKSI.")

with tabs[2]:
    st.header("Batch 3: User dengan Transaksi > 1")
    st.dataframe(df3)

    if 'NAMA_USER' in df3.columns and 'JUMLAH_TRANSAKSI' in df3.columns:
        df3_sorted = df3.sort_values('JUMLAH_TRANSAKSI', ascending=True)
        fig, ax = plt.subplots(figsize=(10, max(4, len(df3) * 0.5)))
        ax.barh(df3_sorted['NAMA_USER'], df3_sorted['JUMLAH_TRANSAKSI'], color='lightcoral')
        ax.set_xlabel("Jumlah Transaksi")
        ax.set_title("User dengan Transaksi Lebih dari 1")
        st.pyplot(fig)

        top_user = df3.loc[df3['JUMLAH_TRANSAKSI'].idxmax()]
        st.info(f"🏆 User paling aktif: **{top_user['NAMA_USER']}** ({int(top_user['JUMLAH_TRANSAKSI'])} transaksi)")
    else:
        st.warning("Kolom tidak sesuai di Query 3. Pastikan VIEW menghasilkan NAMA_USER dan JUMLAH_TRANSAKSI.")

with tabs[3]:
    st.header("Batch 4: Penggunaan Metode Pembayaran")
    st.dataframe(df4)

    if 'NAMA_PEMBAYARAN' in df4.columns and 'JUMLAH_PEMBAYARAN' in df4.columns:
        fig, ax = plt.subplots(figsize=(9, 5))
        ax.bar(df4['NAMA_PEMBAYARAN'], df4['JUMLAH_PEMBAYARAN'], color='mediumseagreen')
        ax.set_ylabel("Jumlah Transaksi")
        ax.set_title("Frekuensi Metode Pembayaran")
        plt.xticks(rotation=45)
        st.pyplot(fig)

        top_metode = df4.loc[df4['JUMLAH_PEMBAYARAN'].idxmax()]
        st.info(f"💳 Metode terpopuler: **{top_metode['NAMA_PEMBAYARAN']}** ({int(top_metode['JUMLAH_PEMBAYARAN'])} transaksi)")
    else:
        st.warning("Kolom tidak sesuai di Query 4. Pastikan VIEW menghasilkan NAMA_PEMBAYARAN dan JUMLAH_PEMBAYARAN.")


with tabs[4]:
    st.header("Batch 5: Tren Penjualan Harian")
    st.dataframe(df5)

    if 'TANGGAL' in df5.columns and 'TOTAL_BAYAR' in df5.columns:
        df5['TANGGAL'] = pd.to_datetime(df5['TANGGAL'])
        df5 = df5.sort_values('TANGGAL')

        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(df5['TANGGAL'], df5['TOTAL_BAYAR'], marker='o', linestyle='-', color='purple')
        ax.set_title("Tren Pendapatan Harian")
        ax.set_xlabel("Tanggal")
        ax.set_ylabel("Pendapatan (Rp)")
        ax.grid(True)
        plt.xticks(rotation=45)
        st.pyplot(fig)
    else:
        st.warning("Kolom tidak sesuai di Query 5. Pastikan VIEW menghasilkan TANGGAL dan TOTAL_BAYAR.")