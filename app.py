import streamlit as st


st.set_page_config(page_title="Konversi Besaran Fisik", page_icon="")


# Fungsi untuk menghitung konversi 
def konversi(nilai, faktor_asal, faktor_tujuan):
    hasil = nilai * faktor_asal / faktor_tujuan
    return hasil


# Tampilan web
st.title("KONVERTER SATUAN TEKNIK")
st.caption("untuk our future engineer🛸🦺⚙")


with st.sidebar:
    st.write("**Kelompok 18**")
    st.write("Muhammad Nur Rhozyqin Rantauan (16926299)")
    st.write("Chairani Adia Natalie (16926295)")
    st.write("Syarifah Aini (16926291)")
    st.write("Chrismes Dapotnagok Junior Siburian (16926303)")

# Pilih kategori
daftar_kategori = ["Kecepatan", "Panjang", "Tekanan", "Massa", "Suhu",
                   "Gaya", "Energi", "Daya", "Sudut"]
pilihan_kategori = st.selectbox("Pilih kategori", daftar_kategori)
kategori = daftar_kategori.index(pilihan_kategori) + 1   # jadi angka 1-9 seperti kodemu

# data kategori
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

# Memasukkan nilai
nilai = st.number_input("Masukkan nilai", value=1.0, format="%g")

# Pilih satuan asal
pilihan_asal = st.selectbox("Pilih satuan asal", satuan)
asal = satuan.index(pilihan_asal) + 1   # nomor satuan 1,2,3... seperti kodemu

# Tombol
if st.button("Konversi", type="primary", use_container_width=True):

    st.subheader("HASIL KONVERSI")

    for i in range(len(satuan)):

        if i != asal - 1:

            # Konversi suhu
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

            # Konversi satuan lainnya
            else:
                hasil = konversi(
                    nilai,
                    faktor[asal - 1],
                    faktor[i]
                )

            # print
            st.success(f"{nilai:g} {satuan[asal - 1]} = {round(hasil, 6)} {satuan[i]}")

st.divider()
st.caption("Semangatt teman-teman, good luck!")
st.caption("Dibuat oleh Kelompok 18 - WI1102 Berpikir Komputasional - FTMD ITB 2026")
