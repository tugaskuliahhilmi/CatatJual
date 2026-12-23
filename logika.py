
# BASE CLASS - class induk buat semua class lain

class Aplikasi:
    def __init__(self):
        # Constructor - jalan pas object dibikin
        pass

# CLASS KEUANGAN - inherit dari Aplikasi, buat ngitung duit masuk keluar

class Keuangan(Aplikasi):
    def hitung_total(self, penjualan):
        # Mulai dari 0 dulu
        total_pendapatan = 0
        total_modal = 0
        # Loop setiap barang yang dijual
        for item in penjualan:
            # Pendapatan = jumlah barang x harga jual
            total_pendapatan = total_pendapatan + (item['qty'] * item['harga_jual'])
            # Modal = jumlah barang x modal per barang
            total_modal = total_modal + (item['qty'] * item['modal'])
        # Balikin 2 nilai sekaligus
        return total_pendapatan, total_modal

    def hitung_laba_bersih(self, total_pendapatan, total_modal, beban):
        # Laba = pendapatan - modal - beban operasional
        laba_bersih = total_pendapatan - total_modal - beban
        return laba_bersih

    def update_beban(self, beban_baru):
        # Update nilai beban operasional
        return beban_baru

# CLASS VALIDASI - inherit dari Aplikasi, cek inputnya bener apa nggak

class Validasi(Aplikasi):
    def validasi_input(self, nama, qty, harga_jual, modal):
        # Nama barang nggak boleh kosong
        if nama == "":
            return False, "Nama barang tidak boleh kosong"
        # Jumlah barang harus lebih dari 0
        if qty <= 0:
            return False, "Qty harus lebih dari 0"
        # Harga jual harus lebih dari 0
        if harga_jual <= 0:
            return False, "Harga jual harus lebih dari 0"
        # Modal nggak boleh negatif
        if modal < 0:
            return False, "Modal tidak boleh negatif"
        # Kalau semua aman, return True
        return True, ""

# CLASS PENJUALAN - inherit dari Aplikasi, buat tambah, ubah, hapus data

class Penjualan(Aplikasi):
    def tambah(self, nama, qty, harga_jual, modal, penjualan_list):
        # Masukin data baru ke list penjualan
        penjualan_list.append({
            'nama': nama,
            'qty': qty,
            'harga_jual': harga_jual,
            'modal': modal
        })

    def ubah(self, index, nama, qty, harga_jual, modal, penjualan_list):
        # Ganti data di index yang dipilih
        penjualan_list[index] = {
            'nama': nama,
            'qty': qty,
            'harga_jual': harga_jual,
            'modal': modal
        }

    def hapus(self, index, penjualan_list):
        # Hapus data di index yang dipilih
        penjualan_list.pop(index)

    def get_by_index(self, index, penjualan_list):
        # Ambil data di index yang dipilih
        return penjualan_list[index]
