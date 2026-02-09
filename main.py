import time
import random


def dramatic_print(text):
    print(text)
    time.sleep(0.5)


def game_utama():
    dramatic_print("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Siapa namamu? ")
    dramatic_print(f"Selamat datang, {nama}! Kamu berdiri di persimpangan.")
    dramatic_print("Di hadapanmu ada dua jalur:\n1) Lembah Coding\n2) Gunung Bug")
    dramatic_print("3) Sungai Python")

    nyawa = 100
    SWORD_ART = r"""
       />_________________________________
 [########[]_________________________________>
       \>\
    """

    SKULL_ART = r"""
       .-''''-.
      /  .--.  \
     /  /    \  \
     |  |    |  |
     |  |.-""-.|
    ///`.::::.`\\\
   ||| ::/  \:: ;;;
   ||; ::\__/:: ;;;
    \\\\ '::::' ///
     `=':-..-'=`
    """

    game_over = False

    while True:
        choice = input("Pilih jalur (ketik '1' atau '2', atau nama jalur): ").strip().lower()

        if choice in ("1", "lembah coding", "lembah"):
            dramatic_print("Kamu memilih Lembah Coding. Udara di sini penuh inspirasi dan snippet.")
            location = "Lembah Coding"
            break
        elif choice in ("3", "sungai python", "sungai"):
            dramatic_print("Kamu mendengar gemericik air. Sungai Python mengalir deras, penuh misteri.")
            location = "Sungai Python"
            break
        elif choice in ("2", "gunung bug", "gunung"):
            dramatic_print("Kamu memilih Gunung Bug. Kabutnya penuh error dan stack trace.")
            location = "Gunung Bug"
            break
        else:
            nyawa -= 20
            dramatic_print("Pilihan tidak dikenal! Kamu tersesat sejenak dan kehilangan tenaga.")
            dramatic_print(f"Nyawa berkurang 20. Sisa nyawa: {nyawa}")
            if nyawa <= 0:
                dramatic_print(SKULL_ART)
                dramatic_print("Kamu kehabisan nyawa. Petualangan berakhir.")
                game_over = True
                break

    if not game_over:
        # Tambahkan elemen keberuntungan: hasil tidak selalu sama
        roll = random.random()
        success_chance = 0.6 if location == "Lembah Coding" else 0.5
        # Peluang berbeda berdasarkan lokasi
        if location == "Lembah Coding":
            success_chance = 0.6
        elif location == "Gunung Bug":
            success_chance = 0.5
        else:  # Sungai Python
            success_chance = 0.7

        if roll < success_chance:
            dramatic_print("Keberuntungan memihakmu!")
            dramatic_print(SWORD_ART)
            if location == "Sungai Python":
                nyawa = min(100, nyawa + 30)
                dramatic_print("Arus membawamu ke tempat yang aman. Nyawamu pulih sedikit.")
                dramatic_print(f"Sisa nyawa: {nyawa}")
            else:
                dramatic_print("Kamu berhasil melalui tantangan dan menemukan harta kecil.")
        else:
            # Kegagalan memiliki efek berbeda
            if location == "Sungai Python":
                nyawa -= 40
                dramatic_print("Arus menyeretmu! Kamu hampir tenggelam...")
            else:
                nyawa -= 50
                dramatic_print("Sayang sekali, kesalahan fatal terjadi...")

            dramatic_print(SKULL_ART)
            if nyawa <= 0:
                dramatic_print("Kamu kehabisan nyawa. Petualangan berakhir.")
                game_over = True
            else:
                dramatic_print(f"Kamu selamat tapi terluka. Sisa nyawa: {nyawa}")

    # Minta pemain main lagi (gunakan 'mau' untuk ya dan 'tidak' untuk tidak)
    lagi = input("Mau main lagi? (mau/tidak): ").strip().lower()
    return lagi.startswith('m')


if __name__ == "__main__":
    while game_utama():
        pass