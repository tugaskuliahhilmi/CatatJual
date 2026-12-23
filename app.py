import streamlit as st
from logika import Keuangan, Validasi, Penjualan

# INISIALISASI DATA - bikin variabel buat nyimpen data di browser
if 'penjualan' not in st.session_state:
    st.session_state.penjualan = []
if 'beban' not in st.session_state:
    st.session_state.beban = 0

# INISIALISASI OBJECT CLASS - bikin object dari tiap class
keuangan = Keuangan()
validasi = Validasi()
penjualan = Penjualan()

# HEADER - judul aplikasi
st.title("CatatJual - Pencatatan Penjualan UMKM")
if "pesan" in st.session_state:
    st.success(st.session_state.pop("pesan"))

# PERHITUNGAN - panggil class Keuangan buat ngitung total
total_pendapatan, total_modal = keuangan.hitung_total(st.session_state.penjualan)
laba_bersih = keuangan.hitung_laba_bersih(total_pendapatan, total_modal, st.session_state.beban)

# TAMPILKAN RINGKASAN - show total pendapatan, modal, beban, sama laba
st.subheader("Ringkasan Keuangan")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Pendapatan", f"Rp {total_pendapatan:,.0f}")
col2.metric("Total Modal", f"Rp {total_modal:,.0f}")
col3.metric("Beban Operasional", f"Rp {st.session_state.beban:,.0f}")
col4.metric("Laba Bersih", f"Rp {laba_bersih:,.0f}")

# TAMPILKAN TABEL - show semua data penjualan
st.subheader("Data Penjualan")
if st.session_state.penjualan:
    st.table(st.session_state.penjualan)
else:
    st.write("Belum ada data penjualan")

st.divider()

# MENU - bikin tab buat tiap menu
st.subheader("Menu")
tab1, tab2, tab3, tab4 = st.tabs(["Tambah Penjualan", "Ubah Baris", "Hapus Baris", "Beban Operasional"])

# TAB 1: TAMBAH - form buat tambah data baru
with tab1:
    st.write("Tambah data penjualan baru")
    # Input buat nama barang, jumlah, harga jual, sama modal
    nama = st.text_input("Nama Barang", key="nama_baru")
    qty = st.number_input("Qty", min_value=1, step=1, key="qty_baru")
    harga_jual = st.number_input("Harga Jual", min_value=1, key="harga_baru")
    modal = st.number_input("Modal per Unit", min_value=0, key="modal_baru")

    # Kalau tombol tambah diklik
    if st.button("Tambah", key="btn_tambah"):
        # Cek dulu inputnya valid apa nggak
        valid, pesan = validasi.validasi_input(nama, qty, harga_jual, modal)
        if valid:
            # Kalau valid, tambah ke list
            penjualan.tambah(nama, qty, harga_jual, modal, st.session_state.penjualan)
            st.session_state.pesan = "Data berhasil ditambahkan!"
            st.rerun()
        else:
            # Kalau nggak valid, show error
            st.error(pesan)

# TAB 2: UBAH - form buat edit data yang udah ada
with tab2:
    st.write("Ubah data penjualan")
    if st.session_state.penjualan:
        # Input nomor baris yang mau diubah
        no_ubah = st.number_input("Nomor baris yang ingin diubah", min_value=0, max_value=len(st.session_state.penjualan) - 1, step=1, key="no_ubah")
        # Ambil data di baris yang dipilih
        item = penjualan.get_by_index(no_ubah, st.session_state.penjualan)

        # Bungkus form biar user harus submit dulu (nggak ke-trigger nggak sengaja)
        with st.form(key="form_ubah"):
            st.write(f"Data baris {no_ubah}: {item}")
            # Input dengan nilai default dari data yang dipilih
            nama_ubah = st.text_input("Nama Barang", value=item['nama'])
            qty_ubah = st.number_input("Qty", min_value=1, step=1, value=item['qty'])
            harga_ubah = st.number_input("Harga Jual", min_value=1, value=item['harga_jual'])
            modal_ubah = st.number_input("Modal per Unit", min_value=0, value=item['modal'])

            # Kalau tombol ubah diklik
            submitted = st.form_submit_button("Ubah")
            if submitted:
                # Cek dulu inputnya valid apa nggak
                valid, pesan = validasi.validasi_input(nama_ubah, qty_ubah, harga_ubah, modal_ubah)
                if valid:
                    # Kalau valid, ubah data di list
                    penjualan.ubah(no_ubah, nama_ubah, qty_ubah, harga_ubah, modal_ubah, st.session_state.penjualan)
                    st.session_state.pesan = "Data berhasil diubah!"
                    st.rerun()
                else:
                    # Kalau nggak valid, show error
                    st.error(pesan)
    else:
        st.write("Belum ada data untuk diubah")

# TAB 3: HAPUS - form buat hapus data
with tab3:
    st.write("Hapus data penjualan")
    if st.session_state.penjualan:
        # Bungkus form biar user harus submit dulu
        with st.form(key="form_hapus"):
            # Input nomor baris yang mau dihapus
            no_hapus = st.number_input("Nomor baris yang ingin dihapus", min_value=0, max_value=len(st.session_state.penjualan) - 1, step=1, key="no_hapus")
            # Kalau tombol hapus diklik
            submitted = st.form_submit_button("Hapus")
            if submitted:
                # Hapus data di index yang dipilih
                penjualan.hapus(no_hapus, st.session_state.penjualan)
                st.session_state.pesan = "Data berhasil dihapus!"
                st.rerun()
    else:
        st.write("Belum ada data untuk dihapus")

# TAB 4: BEBAN - form buat update beban operasional
with tab4:
    st.write("Input beban operasional")
    # Input beban operasional
    beban_baru = st.number_input("Beban Operasional", min_value=0, value=st.session_state.beban, key="beban_baru")
    # Kalau tombol simpan diklik
    if st.button("Simpan Beban", key="btn_beban"):
        # Update nilai beban
        st.session_state.beban = keuangan.update_beban(beban_baru)
        st.session_state.pesan = "Beban operasional berhasil diupdate!"
        st.rerun()