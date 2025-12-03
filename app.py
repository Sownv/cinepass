import streamlit as st

st.title("🎬 CINEPASS BIOSKOP")

st.write("Selamat datang di aplikasi pemesanan tiket bioskop.")

# List film
teater_data = {
    1: [
        ("Avengers Endgame", "09.00-11.30", 50000),
        ("Spiderman No Way Home", "12.00-14.30", 45000),
        ("The Batman", "15.00-17.30", 60000)
    ],
    2: [
        ("Joker", "10.00-12.30", 55000),
        ("Inception", "13.00-15.30", 50000),
        ("Interstellar", "16.00-18.30", 65000)
    ]
}

# Input nama
nama = st.text_input("Masukkan nama anda")

# Pilih teater
teater = st.selectbox("Pilih teater", [1, 2])

# Pilih film berdasarkan teater
film_list = teater_data[teater]
film_names = [f"{f[0]} ({f[1]}) - Rp {f[2]:,}".replace(",", ".") for f in film_list]

film_choice = st.selectbox("Pilih film", film_names)

# Ambil info film
index = film_names.index(film_choice)
spec, jam, harga = film_list[index]

# Jumlah tiket
total_tiket = st.number_input("Jumlah tiket yang ingin dibeli", min_value=1, step=1)

# Hitung total
bayar = total_tiket * harga
diskon = 0
total_bayar = bayar

if total_tiket >= 5:
    diskon = int(bayar * 0.10)
    total_bayar = bayar - diskon

# Tampilkan detail harga
st.subheader("💰 Rincian Harga")
st.write(f"Total harga sebelum diskon : Rp {bayar:,}".replace(",", "."))
if total_tiket >= 5:
    st.write(f"Diskon 10%                 : Rp {diskon:,}".replace(",", "."))
st.write(f"Total yang harus dibayar   : Rp {total_bayar:,}".replace(",", "."))

# Input uang pembayaran
uang_bayar = st.number_input("Masukkan jumlah uang pembayaran", min_value=0)

# Hitung kembalian
if uang_bayar >= total_bayar:
    kembalian = uang_bayar - total_bayar
    st.success(f"Kembalian anda: Rp {kembalian:,}".replace(",", "."))
else:
    st.warning("Uang tidak mencukupi.")

# Cetak struk
if st.button("Cetak Struk"):
    st.subheader("🧾 STRUK PEMBELIAN")
    st.write(f"Nama pembeli : {nama}")
    st.write(f"Teater       : {teater}")
    st.write(f"Film         : {spec}")
    st.write(f"Jadwal       : {jam}")
    st.write(f"Jumlah tiket : {total_tiket}")
    st.write(f"Total bayar  : Rp {total_bayar:,}".replace(",", "."))
    st.write(f"Uang bayar   : Rp {uang_bayar:,}".replace(",", "."))
    if uang_bayar >= total_bayar:
        st.write(f"Kembalian    : Rp {kembalian:,}".replace(",", "."))
    st.write("TERIMAKASIH SUDAH MEMESAN TIKET DI CINEPASS BIOSKOP")
