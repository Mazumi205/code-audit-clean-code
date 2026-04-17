# kode perbaikan

DISKON_RATE = 0.1
PAJAK_RATE = 0.05


def hitung_total(harga, jumlah):
    return harga * jumlah


def hitung_diskon(total):
    if total > 100000:
        return total * DISKON_RATE
    return 0


def hitung_pajak(total_setelah_diskon):
    return total_setelah_diskon * PAJAK_RATE


def hitung_total_barang(harga, jumlah):
    total = hitung_total(harga, jumlah)
    diskon = hitung_diskon(total)
    total_setelah_diskon = total - diskon
    pajak = hitung_pajak(total_setelah_diskon)

    return total_setelah_diskon + pajak


def input_barang():
    harga = int(input("Masukkan harga barang: "))
    jumlah = int(input("Masukkan jumlah barang: "))
    return harga, jumlah


def proses_transaksi(jumlah_barang):
    total_semua = 0

    for i in range(jumlah_barang):
        print(f"\nBarang ke-{i+1}")
        harga, jumlah = input_barang()
        total_barang = hitung_total_barang(harga, jumlah)
        total_semua += total_barang

    return total_semua


def tampilkan_total(total):
    print("\n===== HASIL AKHIR =====")
    print(f"Total yang harus dibayar: {total}")


def main():
    print("=== PROGRAM KASIR ===")
    jumlah_barang = int(input("Masukkan jumlah jenis barang: "))

    total = proses_transaksi(jumlah_barang)
    tampilkan_total(total)


if __name__ == "__main__":
    main()