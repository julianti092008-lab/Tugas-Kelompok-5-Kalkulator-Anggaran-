# Program Kalkulator Anggaran & Pengeluaran Harian Mahasiswa

print("=== KALKULATOR ANGGARAN HARIAN MAHASISWA ===")

# 1. Input uang saku dan periode waktu
uang_saku = float(input("Masukkan total uang saku (Rp): "))
jumlah_hari = int(input("Masukkan jumlah hari pemantauan (misal: 7 untuk seminggu): "))

# Menyiapkan list kosong untuk menyimpan pengeluaran
daftar_pengeluaran = []
total_pengeluaran = 0

# 2. Memasukkan pengeluaran harian menggunakan perulangan for dan list
print("\n--- Input Pengeluaran Harian ---")
for hari in range(1, jumlah_hari + 1):
    pengeluaran = float(input(f"Pengeluaran hari ke-{hari} (Rp): "))
    daftar_pengeluaran.append(pengeluaran)
    # Menggunakan operator aritmatika (+) untuk menjumlahkan total
    total_pengeluaran = total_pengeluaran + pengeluaran

# 3. Mengurutkan data menggunakan .sort()
daftar_pengeluaran.sort()

# 4. Menghitung sisa saldo dan persentase menggunakan operator aritmatika (-, /)
sisa_saldo = uang_saku - total_pengeluaran
persentase_sisa = (sisa_saldo / uang_saku) * 100

# 5. Menentukan status keuangan dengan if-elif-else
if persentase_sisa >= 50:
    status = "Hemat"
    pesan = "Mantap! Keuanganmu sangat sehat."
elif persentase_sisa >= 20:
    status = "Waspada"
    pesan = "Hati-hati, mulai kurangi jajan yang tidak perlu."
else:
    status = "Boros"
    pesan = "Waduh! Pengeluaranmu hampir menghabiskan uang saku."

# 6. Menampilkan rekapitulasi hasil
print("\n=== REKAPITULASI KEUANGAN ===")
print("Daftar pengeluaran (terurut dari terkecil):", daftar_pengeluaran)
print(f"Total Uang Saku   : Rp {uang_saku:,.0f}")
print(f"Total Pengeluaran : Rp {total_pengeluaran:,.0f}")
print(f"Sisa Saldo        : Rp {sisa_saldo:,.0f} ({persentase_sisa:.1f}%)")
print(f"Status Keuangan   : {status} -> {pesan}")
