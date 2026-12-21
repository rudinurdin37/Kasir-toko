print("====================================")
print("       PROGRAM KASIR TOKO")
print("====================================")

while True:
    nama_pembeli = input("\nNama Pembeli: ")

    total_belanja = 0

    while True:
        nama_barang = input("\nNama Barang: ")
        harga = float(input("Harga Barang: Rp "))
        jumlah = int(input("Jumlah Barang: "))

        subtotal = harga * jumlah
        total_belanja += subtotal

        print("Subtotal: Rp", subtotal)

        tambah = input("Tambah barang lagi? (y/n): ")

        if tambah.lower() != "y":
            break

    # Menghitung diskon
    if total_belanja >= 500000:
        diskon = 0.20
    elif total_belanja >= 300000:
        diskon = 0.15
    elif total_belanja >= 100000:
        diskon = 0.10
    else:
        diskon = 0

    potongan = total_belanja * diskon
    total_bayar = total_belanja - potongan

    print("\n========== STRUK BELANJA ==========")
    print("Nama Pembeli :", nama_pembeli)
    print("Total Belanja: Rp", total_belanja)
    print("Diskon       :", diskon * 100, "%")
    print("Potongan     : Rp", potongan)
    print("Total Bayar  : Rp", total_bayar)

    # Pembayaran
    uang = float(input("\nUang Pembayaran: Rp "))

    if uang >= total_bayar:
        kembalian = uang - total_bayar
        print("Uang Kembalian: Rp", kembalian)
        print("Terima kasih telah berbelanja!")
    else:
        kekurangan = total_bayar - uang
        print("Uang kurang: Rp", kekurangan)

    ulang = input("\nTransaksi berikutnya? (y/n): ")

    if ulang.lower() != "y":
        print("\nProgram Kasir Selesai.")
        break