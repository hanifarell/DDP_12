import streamlit as st

# 1. FUNGSI BUATAN SENDIRI
# Menghitung total belanja setelah dikurangi diskon dan ditambah pajak (jika ada)
def hitung_total_bayar(harga, jumlah, persen_diskon, pakai_pajak):
    subtotal = harga * jumlah
    nominal_diskon = subtotal * (persen_diskon / 100)
    total_setelah_diskon = subtotal - nominal_diskon
    
    # Logika if/else di dalam fungsi untuk menghitung pajak 10%
    if pakai_pajak:
        pajak = total_setelah_diskon * 0.10
    else:
        pajak = 0
        
    total_akhir = total_setelah_diskon + pajak
    return subtotal, nominal_diskon, total_akhir

# --- TAMPILAN APLIKASI --
st.title("🛒 kasir Arel store")
st.write("Aplikasi penghitung diskon dan total belanja pelanggan.")
st.divider()

# 2. EMPAT WIDGET INPUT
# Widget 1: st.number_input (Input angka untuk harga dan jumlah)
harga_barang = st.number_input("Masukkan Harga Satuan Barang (Rp):", min_value=0, value=50000, step=5000)
jumlah_barang = st.number_input("Masukkan Jumlah Barang:", min_value=1, value=1, step=1)

# Widget 2: st.selectbox (Pilihan kategori member untuk menentukan diskon)
status_member = st.selectbox(
    "Pilih Kategori Pelanggan:",
    ["Bukan Member (Diskon 0%)", "Member Silver (Diskon 15%)", "Member Gold (Diskon 20%)"]
)

# Widget 3: st.checkbox (Pilihan tambahan pajak PPN)
kena_pajak = st.checkbox("Tambahkan Pajak PPN 5%")

# 3. LOGIKA IF/ELSE (Menentukan besaran diskon berdasarkan selectbox)
if status_member == "Member Gold (Diskon 20%)":
    diskon = 20
elif status_member == "Member Silver (Diskon 15%)":
    diskon = 15
else:
    diskon = 0

# Widget 4: st.button (Tombol eksekusi perhitungan)
if st.button("Hitung Total Belanja"):
    # Memanggil fungsi buatan sendiri
    subtotal, potongan, total_bayar = hitung_total_bayar(harga_barang, jumlah_barang, diskon, kena_pajak)
    
    st.divider()
    st.subheader("🗒️ Rincian Pembayaran")
    st.write(f"Subtotal Awal : Rp {subtotal:,.0f}")
    st.write(f"Kategori      : {status_member}")
    
    # 4. OUTPUT ST.METRIC
    st.metric(
        label="Total yang Harus Dibayar", 
        value=f"Rp {total_bayar:,.0f}", 
        delta=f"-Rp {potongan:,.0f} (Hemat Diskon {diskon}%)",
        delta_color="normal"
    )