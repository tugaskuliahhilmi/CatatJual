
# FUNGSI PERHITUNGAN KEUANGAN

def hitung_total(penjualan):
    """Hitung total pendapatan dan total modal dari semua data penjualan"""
    total_pendapatan = 0
    total_modal = 0
    for item in penjualan:
        total_pendapatan = total_pendapatan + (item['qty'] * item['harga_jual'])
        total_modal = total_modal + (item['qty'] * item['modal'])
    return total_pendapatan, total_modal

def hitung_laba_bersih(total_pendapatan, total_modal, beban):
    """Hitung laba bersih = pendapatan - modal - beban operasional"""
    laba_bersih = total_pendapatan - total_modal - beban
    return laba_bersih

# FUNGSI VALIDASI INPUT

def validasi_input(nama, qty, harga_jual, modal):
    """Validasi input penjualan sebelum disimpan"""
    if nama == "":
        return False, "Nama barang tidak boleh kosong"
    if qty <= 0:
        return False, "Qty harus lebih dari 0"
    if harga_jual <= 0:
        return False, "Harga jual harus lebih dari 0"
    if modal < 0:
        return False, "Modal tidak boleh negatif"
    return True, ""

# FUNGSI CRUD (CREATE, READ, UPDATE, DELETE)

def tambah_penjualan(nama, qty, harga_jual, modal, penjualan_list):
    """CREATE: Tambah data penjualan baru ke list"""
    penjualan_list.append({
        'nama': nama,
        'qty': qty,
        'harga_jual': harga_jual,
        'modal': modal
    })
    return True

def ubah_penjualan(index, nama, qty, harga_jual, modal, penjualan_list):
    """UPDATE: Ubah data penjualan berdasarkan index"""
    if 0 <= index < len(penjualan_list):
        penjualan_list[index] = {
            'nama': nama,
            'qty': qty,
            'harga_jual': harga_jual,
            'modal': modal
        }
        return True
    return False

def hapus_penjualan(index, penjualan_list):
    """DELETE: Hapus data penjualan berdasarkan index"""
    if 0 <= index < len(penjualan_list):
        penjualan_list.pop(index)
        return True
    return False

def get_penjualan_by_index(index, penjualan_list):
    """READ: Ambil data penjualan berdasarkan index"""
    if 0 <= index < len(penjualan_list):
        return penjualan_list[index]
    return None

# FUNGSI UPDATE BEBAN OPERASIONAL

def update_beban(beban_baru):
    """Update nilai beban operasional"""
    return beban_baru
