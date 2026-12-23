import streamlit as st
from logika import hitung_total, hitung_laba_bersih, validasi_input, tambah_penjualan, ubah_penjualan, hapus_penjualan, get_penjualan_by_index, update_beban

# INISIALISASI DATA (SESSION STATE)
# Session state menyimpan data di memory browser agar tidak hilang saat rerun
if 'penjualan' not in st.session_state:
    st.session_state.penjualan = []
if 'beban' not in st.session_state:
    st.session_state.beban = 0

# HEADER APLIKASI
st.title("CatatJual - Pencatatan Penjualan UMKM")

# PERHITUNGAN KEUANGAN
# Hitung total menggunakan modul logika
total_pendapatan, total_modal = hitung_total(st.session_state.penjualan)
laba_bersih = hitung_laba_bersih(total_pendapatan, total_modal, st.session_state.beban)

# TAMPILKAN RINGKASAN KEUANGAN
st.subheader("Ringkasan Keuangan")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Pendapatan", f"Rp {total_pendapatan:,.0f}")
col2.metric("Total Modal", f"Rp {total_modal:,.0f}")
col3.metric("Beban Operasional", f"Rp {st.session_state.beban:,.0f}")
col4.metric("Laba Bersih", f"Rp {laba_bersih:,.0f}")

# TAMPILKAN TABEL DATA PENJUALAN
st.subheader("Data Penjualan")
if st.session_state.penjualan:
    st.table(st.session_state.penjualan)
else:
    st.write("Belum ada data penjualan")

st.divider()

# MENU TAB
st.subheader("Menu")

# Tab untuk setiap menu
tab1, tab2, tab3, tab4 = st.tabs(["Tambah Penjualan", "Ubah Baris", "Hapus Baris", "Beban Operasional"])

# TAB 1: TAMBAH PENJUALAN (CREATE)
with tab1:
    st.write("Tambah data penjualan baru")
    # Input form
    nama = st.text_input("Nama Barang", key="nama_baru")
    qty = st.number_input("Qty", min_value=1, step=1, key="qty_baru")
    harga_jual = st.number_input("Harga Jual", min_value=1, key="harga_baru")
    modal = st.number_input("Modal per Unit", min_value=0, key="modal_baru")

    # Handle tombol tambah
    if st.button("Tambah", key="btn_tambah"):
        valid, pesan = validasi_input(nama, qty, harga_jual, modal)
        if valid:
            tambah_penjualan(nama, qty, harga_jual, modal, st.session_state.penjualan)
            st.success("Data berhasil ditambahkan!")
            st.rerun()
        else:
            st.error(pesan)

# TAB 2: UBAH BARIS (UPDATE)
with tab2:
    st.write("Ubah data penjualan")
    if st.session_state.penjualan:
        # Input nomor baris
        no_ubah = st.number_input("Nomor baris yang ingin diubah", min_value=1, max_value=len(st.session_state.penjualan), step=1, key="no_ubah")
        # Ambil data baris yang dipilih
        item = get_penjualan_by_index(no_ubah - 1, st.session_state.penjualan)

        if item is not None:
            with st.form(key="form_ubah"):
                st.write(f"Data baris {no_ubah}: {item}")
                # Input form dengan nilai default dari data yang dipilih
                nama_ubah = st.text_input("Nama Barang", value=item['nama'])
                qty_ubah = st.number_input("Qty", min_value=1, step=1, value=item['qty'])
                harga_ubah = st.number_input("Harga Jual", min_value=1, value=item['harga_jual'])
                modal_ubah = st.number_input("Modal per Unit", min_value=0, value=item['modal'])

                # Handle tombol ubah
                submitted = st.form_submit_button("Ubah")
                if submitted:
                    valid, pesan = validasi_input(nama_ubah, qty_ubah, harga_ubah, modal_ubah)
                    if valid:
                        berhasil = ubah_penjualan(no_ubah - 1, nama_ubah, qty_ubah, harga_ubah, modal_ubah, st.session_state.penjualan)
                        if berhasil:
                            st.success("Data berhasil diubah!")
                            st.rerun()
                        else:
                            st.error("Nomor baris tidak valid!")
                    else:
                        st.error(pesan)
        else:
            st.error("Nomor baris tidak valid!")
    else:
        st.write("Belum ada data untuk diubah")

# TAB 3: HAPUS BARIS (DELETE)
with tab3:
    st.write("Hapus data penjualan")
    if st.session_state.penjualan:
        with st.form(key="form_hapus"):
            # Input nomor baris
            no_hapus = st.number_input("Nomor baris yang ingin dihapus", min_value=1, max_value=len(st.session_state.penjualan), step=1, key="no_hapus")
            # Handle tombol hapus
            submitted = st.form_submit_button("Hapus")
            if submitted:
                berhasil = hapus_penjualan(no_hapus - 1, st.session_state.penjualan)
                if berhasil:
                    st.success("Data berhasil dihapus!")
                    st.rerun()
                else:
                    st.error("Nomor baris tidak valid!")
    else:
        st.write("Belum ada data untuk dihapus")

# TAB 4: BEBAN OPERASIONAL
with tab4:
    st.write("Input beban operasional")
    beban_baru = st.number_input("Beban Operasional", min_value=0, value=st.session_state.beban, key="beban_baru")
    if st.button("Simpan Beban", key="btn_beban"):
        st.session_state.beban = update_beban(beban_baru)
        st.success("Beban operasional berhasil diupdate!")
        st.rerun()
