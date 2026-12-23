# CatatJual

Aplikasi pencatatan penjualan UMKM berbasis web dengan Python dan Streamlit untuk membantu pengusaha mencatat transaksi penjualan, menghitung total pendapatan, modal, dan laba bersih, serta mengelola data penjualan (tambah, ubah, hapus).

Proyek Akhir Dasar-Dasar Pemrograman, Kelompok [Nomor Kelompok], STT Terpadu Nurul Fikri.

- **Tautan aplikasi:** [tautan aplikasi Streamlit]
- **Repositori GitHub:** [tautan GitHub]
- **Video demo:** [tautan video]
- **Data awal pengujian:** `[1] Pancong` (qty `12`, harga jual `12000`, modal `10000`; total 1 data penjualan)

## Fitur utama
1. Class `Aplikasi` sebagai base class dengan inheritance (class induk untuk Keuangan, Validasi, Penjualan)
2. Perhitungan keuangan (`Keuangan`): total pendapatan, total modal, dan laba bersih (pendapatan - modal - beban operasional)
3. Validasi input (`Validasi.validasi_input()`): nama tidak kosong, qty > 0, harga jual > 0, modal tidak negatif
4. Manajemen penjualan CRUD (`Penjualan`): tambah (`tambah()`), ubah (`ubah()`), hapus (`hapus()`), dan ambil data (`get_by_index()`)
5. Pengelolaan beban operasional (`Keuangan.update_beban()`): update biaya operasional usaha

## Struktur file
app.py - Antarmuka Streamlit (tampilan ringkasan keuangan, tabel data penjualan, menu CRUD dengan tabs)
logika.py - Class `Aplikasi` (base class), `Keuangan`, `Validasi`, `Penjualan` dengan inheritance
requirements.txt - Daftar dependensi (mis. `streamlit`)
README.md - Dokumentasi proyek

## Menjalankan di komputer
cd CatatJual
pip install -r requirements.txt
streamlit run app.py

## Ringkasan pengujian
- **S01 (Normal):** Tambah penjualan `Martabak Manis` (qty `5`, harga jual `15000`, modal `10000`) — Lulus
- **S02 (Normal):** Ubah data `Pancong` menjadi qty `20`, harga jual `15000`, modal `12000` — Lulus
- **S03 (Normal):** Hapus data penjualan pada index `0` — Lulus
- **S04 (Normal):** Update beban operasional menjadi `50000` — Lulus
- **S05 (Salah):** Uji input nama kosong (qty `10`, harga jual `20000`, modal `15000`) — Gagal (pesan error "Nama barang tidak boleh kosong" muncul)
- **Ringkasan:** 4 dari 5 skenario lulus

## Anggota
[0110226023] - [Hilmi Farrel Firjatullah] - [Antarmuka dan Deploy]
[0110226028] - [Muhammad Firas Alfairobi] - [Pengembang Logika]
[0110226161] - [Davis Kresna Hadi] - [Analis dan Perancang]
[0110226022] - [Muhammad Ramadhani] - [Penguji dan Dokumentasi]

Video demo: [tautan video]

## Referensi dan penggunaan AI
- Penyimpanan data menggunakan st.session_state (tanpa basis data eksternal, sehingga data reset saat sesi berakhir atau halaman dimuat ulang).
- Devin AI: Membantu memisahkan logika dan UI, implementasi OOP dengan inheritance, dan penulisan dokumentasi.
- docs.streamlit.io: Referensi penggunaan st.session_state, st.form(), dan deployment Streamlit.
- RPS Dasar-Dasar Pemrograman (KMIE11002TI): STT Terpadu Nurul Fikri, 2026-1.
