# CatatJual

CatatJual adalah aplikasi web sederhana untuk mencatat penjualan UMKM dan merekap keuangannya, dibuat dengan Python dan Streamlit.

**Tautan aplikasi:** (isi setelah deploy) https://....streamlit.app

## Fitur
- Tambah, ubah, dan hapus data penjualan
- Input beban operasional
- Ringkasan total pendapatan, total modal, beban, dan laba bersih
- Validasi input (nama barang tidak boleh kosong, batas angka minimum)

## Struktur file
- `app.py`: tampilan Streamlit
- `logika.py`: class `Transaksi`, validasi, dan perhitungan rekap
- `requirements.txt`: daftar pustaka

## Cara menjalankan
```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Keterbatasan
Data hanya tersimpan selama sesi dan hilang saat halaman di-refresh.

## Anggota (Kelompok Ada Kadarnya, TI01)
- Hilmi Farrel Firjatullah (0110226023)
- Muhammad Firas Alfairobi (0110226028)
- Muhammad Ramadhani (0110226022)
- Davis Kresna Hadi (0110226161)




ini kontribusi
