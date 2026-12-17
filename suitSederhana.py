import random

def cetak_menu():
    print("Silahkan pilih menu berikut : ")
    print("1. Mulai Bermain")
    print("2. Keluar")

def tentukan_pemenang(pemain, komputer):
    if pemain == komputer:
        return "Seri"
    elif pemain == "batu" and komputer == "gunting":
        return "Menang"
    elif pemain == "gunting" and komputer == "kertas":
        return "Menang"
    elif pemain == "kertas" and komputer == "batu":
        return "Menang"
    else:
        return "Kalah"

pilihan_tersedia = ["batu", "gunting", "kertas"]

print("Selamat datang dipermainan suit sederhana")
while True:
    cetak_menu()
    menu = input("Pilih menu [1, 2]: ").strip()
    print("\n")

    if menu == "1":
        print("Permainan dimulai")
        pemain = input("Masukkan pilihan (batu, gunting, kertas): ").strip().lower()

        if pemain not in pilihan_tersedia:
            print("Pilihan tidak valid")
            continue

        acak_pilihan = random.randrange(len(pilihan_tersedia))
        komputer = pilihan_tersedia[acak_pilihan]

        hasil = tentukan_pemenang(pemain, komputer)

        print(f"\nPilihan anda     : {pemain}")
        print(f"Pilihan komputer : {komputer}")
        print(f"Hasil akhir      : {hasil}\n")

    elif menu == "2":
        print("Terima kasih sudah bermain >_<")
        break

    else:
        print("Pilihan menu tidak valid!")

