import streamlit as st

# =====================================================
# VERSI WEB dari "PROGRAM KONVERSI BESARAN FISIK"
# Kode konversi di bawah SAMA dengan kodemu (Project_2_berkom.py).
# Yang diganti cuma input() -> widget web dan print() -> st.write()
# Jalankan dengan:  streamlit run app.py
# =====================================================

st.set_page_config(page_title="Konversi Besaran Fisik", page_icon="🔧")


# Fungsi untuk menghitung konversi (SAMA PERSIS dengan kodemu)
def konversi(nilai, faktor_asal, faktor_tujuan):
    hasil = nilai * faktor_asal / faktor_tujuan
    return hasil


# ===== TAMPILAN WEB =====
st.title("🔧 PROGRAM KONVERSI BESARAN FISIK")
st.caption("Pilih kategori, masukkan nilai, pilih satuan asal, lalu klik Konversi.")

# >>> TAMBAH DI SINI (sidebar, logo, nama kelompok, dll)
# with st.sidebar:
#     st.write("Kelompok X: nama1, nama2, nama3")

# Pilih kategori (menggantikan input("Pilih kategori: "))
daftar_kategori = ["Kecepatan", "Panjang", "Tekanan", "Massa", "Suhu",
                   "Gaya", "Energi", "Daya", "Sudut"]
pilihan_kategori = st.selectbox("Pilih kategori", daftar_kategori)
kategori = daftar_kategori.index(pilihan_kategori) + 1   # jadi angka 1-9 seperti kodemu

# ===== DATA KATEGORI (SAMA dengan kodemu) =====
if kategori == 1:
    nama = "Kecepatan"
    satuan = ["m/s", "km/jam", "knot", "mph"]
    faktor = [1, 0.277777778, 0.514444444, 0.44704]

elif kategori == 2:
    nama = "Panjang"
    satuan = ["m", "km", "ft", "nm"]
    faktor = [1, 1000, 0.3048, 1852]

elif kategori == 3:
    nama = "Tekanan"
    satuan = ["Pa", "kPa", "bar", "psi", "atm"]
    faktor = [1, 1000, 100000, 6894.757293, 101325]

elif kategori == 4:
    nama = "Massa"
    satuan = ["kg", "g", "lb"]
    faktor = [1, 0.001, 0.45359237]

elif kategori == 5:
    nama = "Suhu"
    satuan = ["C", "K", "F"]

elif kategori == 6:
    nama = "Gaya"
    satuan = ["N", "kN", "kgf", "lbf"]
    faktor = [1, 1000, 9.80665, 4.448221615]

elif kategori == 7:
    nama = "Energi"
    satuan = ["J", "kJ", "kWh", "kal"]
    faktor = [1, 1000, 3600000, 4.184]

elif kategori == 8:
    nama = "Daya"
    satuan = ["W", "kW", "hp"]
    faktor = [1, 1000, 745.699872]

elif kategori == 9:
    nama = "Sudut"
    satuan = ["rad", "derajat"]
    pi = 3.141592653589793
    faktor = [1, pi / 180]

# Memasukkan nilai (menggantikan input("Masukkan nilai: "))
nilai = st.number_input("Masukkan nilai", value=1.0, format="%g")

# Pilih satuan asal (menggantikan daftar satuan + input("Pilih satuan asal: "))
pilihan_asal = st.selectbox("Pilih satuan asal", satuan)
asal = satuan.index(pilihan_asal) + 1   # nomor satuan 1,2,3... seperti kodemu

# Tombol (menggantikan Enter di terminal)
if st.button("Konversi", type="primary", use_container_width=True):

    st.subheader("===== HASIL KONVERSI =====")

    for i in range(len(satuan)):

        if i != asal - 1:

            # Konversi suhu (SAMA dengan kodemu)
            if kategori == 5:

                if asal == 1:
                    celsius = nilai

                elif asal == 2:
                    celsius = nilai - 273.15

                else:
                    celsius = (nilai - 32) * 5 / 9

                if i == 0:
                    hasil = celsius

                elif i == 1:
                    hasil = celsius + 273.15

                else:
                    hasil = celsius * 9 / 5 + 32

            # Konversi satuan lainnya (SAMA dengan kodemu)
            else:
                hasil = konversi(
                    nilai,
                    faktor[asal - 1],
                    faktor[i]
                )

            # print(...) diganti st.write(...)
            st.write(f"{nilai:g} {satuan[asal - 1]} = {round(hasil, 6)} {satuan[i]}")

# >>> TAMBAH FITUR BARU DI SINI (grafik, riwayat, tombol lain, dll)
