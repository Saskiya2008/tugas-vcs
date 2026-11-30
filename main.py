def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
       return "Error: tidak bisa dibagi nol"
    return a / b

def main():
    print("=== KALKULATOR SEDERHANA ===")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")

    pilihan = input("Pilih operasi (1/2/3/4): ").strip()
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    print("Pilihan:", pilihan, "| Angka:", angka1, "dan", angka2)


if __name__ == "__main__":
    main()