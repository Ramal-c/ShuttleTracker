# ==========================================
# DATA HALTE & POSISI SHUTTLE
# ==========================================
HALTE = ["Entrance Gate", "GKU 2", "GKU 3"]
POSISI_HALTE = [0.0, 1.0, 2.5]  # Posisi tiap halte dalam kilometer (km)
PANJANG_RUTE = 3.0              # Total jarak 1 putaran rute kampus (km)

# Simulasi posisi shuttle saat ini (baru melewati Entrance Gate di km 0.2)
posisi_shuttle = 0.2
kecepatan_shuttle = 12.0        # Kecepatan rata-rata shuttle (km/jam)


# ==========================================
# FUNGSI-FUNGSI PROGRAM (def)
# ==========================================
def ambil_input_lokasi():
    """Meminta user memilih lokasi di Entrance Gate, GKU 2, atau GKU 3."""
    print("Daftar Halte Shuttle:")
    print("1. Entrance Gate")
    print("2. GKU 2")
    print("3. GKU 3")

    while True:
        pilihan = input("\nMasukkan lokasi kamu (Entrance Gate / GKU 2 / GKU 3): ").strip().lower()

        if pilihan in ["1", "entrance gate"]:
            return 0
        elif pilihan in ["2", "gku 2"]:
            return 1
        elif pilihan in ["3", "gku 3"]:
            return 2
        else:
            print("Input tidak sesuai. Ketik Entrance Gate, GKU 2, atau GKU 3.")


def hitung_eta(posisi_bus, posisi_tujuan, kecepatan):
    """Menghitung jarak tempuh rute memutar dan estimasi kedatangan (menit)."""
    if posisi_tujuan >= posisi_bus:
        jarak = posisi_tujuan - posisi_bus
    else:
        # Jika shuttle sudah melewati halte user, shuttle memutar 1 putaran penuh
        jarak = (PANJANG_RUTE - posisi_bus) + posisi_tujuan

    eta_menit = (jarak / kecepatan) * 60
    return round(jarak, 2), round(eta_menit, 1)


def tampilkan_hasil(nama_halte, jarak, eta):
    """Menampilkan ETA dan memberi saran jalan kaki jika lebih dari 10 menit."""
    print("\n--- ESTIMASI KEDATANGAN SHUTTLE ---")
    print(f"Lokasi Kamu      : {nama_halte}")
    print(f"Jarak Shuttle    : {jarak} km")
    print(f"Estimasi Arrival : {eta} menit")

    if eta > 10:
        print("Saran            : Waktu tunggu > 10 menit. Disarankan untuk JALAN KAKI.")
    else:
        print("Saran            : Shuttle segera tiba. Silakan menunggu di halte.")
    print("-----------------------------------")


# ==========================================
# PROGRAM UTAMA
# ==========================================
def main():
    indeks_halte = ambil_input_lokasi()
    nama_halte = HALTE[indeks_halte]
    posisi_tujuan = POSISI_HALTE[indeks_halte]

    jarak, eta = hitung_eta(posisi_shuttle, posisi_tujuan, kecepatan_shuttle)
    tampilkan_hasil(nama_halte, jarak, eta)


main()