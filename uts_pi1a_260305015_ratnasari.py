# Tugas UTS Pemrograman Dasar - Ratna Sari (260305015)

# Identitas
print("=======================================================")
print("                      RATNA KRIYA                      ")
print("           Kasir : Ratna Sari | NIM : 260305015        ")
print("=======================================================")

# Input data
nama_pembeli = input("Nama Pembeli: ")

harga1 = float(input("Harga Kendi Tanah Liat Ukir Penakak (Rp): "))
qty1 = int(input("Jumlah Kendi Tanah Liat Ukir Penakak: "))

harga2 = float(input("Harga Cobek & Ulekan Terakota Masbagik (Rp): "))
qty2 = int(input("Jumlah Cobek & Ulekan Terakota Masbagik: "))

status_member = input("Status Member (ya/tidak): ")
uang_bayar = float(input("Jumlah Uang Bayar (Rp): "))

# Hitung subtotal, PPN 11%, dan total bayar
subtotal = (harga1 * qty1) + (harga2 * qty2)
ppn = subtotal * 0.11
total_bayar = subtotal + ppn

# Cek kelayakan voucher
dapat_voucher = (total_bayar >= 100000) and (status_member.lower() == 'ya')

# Hitung dan pecah kembalian
kembalian = int(uang_bayar - total_bayar)

pecahan_50rb = kembalian // 50000
sisa = kembalian % 50000

pecahan_20rb = sisa // 20000
sisa = sisa % 20000

pecahan_10rb = sisa // 10000
sisa = sisa % 10000

pecahan_5rb = sisa // 5000
sisa = sisa % 5000

pecahan_2rb = sisa // 2000
sisa = sisa % 2000

pecahan_1rb = sisa // 1000
sisa_receh = sisa % 1000

# Cetak struk belanja
print("\n------------------- STRUK BELANJA ---------------------")
print(f"Nama Pembeli   : {nama_pembeli}")
print(f"Subtotal       : Rp{subtotal:,.0f}")
print(f"PPN (11%)      : Rp{ppn:,.0f}")
print(f"Total Bayar    : Rp{total_bayar:,.0f}")
print(f"Uang Bayar     : Rp{uang_bayar:,.0f}")
print(f"Kembalian      : Rp{kembalian:,.0f}")
print(f"Dapat Voucher  : {dapat_voucher}")
print("-------------------------------------------------------")
print("Rincian Pecahan Kembalian:")
print(f"Rp50.000 : {pecahan_50rb} lembar")
print(f"Rp20.000 : {pecahan_20rb} lembar")
print(f"Rp10.000 : {pecahan_10rb} lembar")
print(f"Rp5.000  : {pecahan_5rb} lembar")
print(f"Rp2.000  : {pecahan_2rb} lembar")
print(f"Rp1.000  : {pecahan_1rb} lembar")
print(f"Sisa     : Rp{sisa_receh:,.0f}")
print("=======================================================")
