import time
import os

STOPS = ["Entrance Gate", "GKU 2", "GKU 3"]
STOP_POSITIONS = [0.0, 1.0, 2.4]  # Posisi halte dalam rute memutar (km)
TOTAL_LOOP_KM = 3.0               # Total jarak 1 putaran kampus (km)

SHUTTLE_ID = "ITB-JTN-01"
shuttle_pos = 0.2                 # Posisi shuttle saat ini (0.2 km setelah Entrance Gate)
shuttle_speed = 12.0              # Kecepatan rata-rata shuttle (km/jam)
check_history = []                # Menyimpan riwayat pengecekan user


# ==========================================
# FUNGSI TAMPILAN & UX (def)
# ==========================================
def clear_screen():
    """Membersihkan layar terminal (kompatibel untuk macOS, Linux, dan Windows)."""
    os.system('cls' if os.name == 'nt' else 'clear')


def main_menu():
    """Menampilkan halaman utama program."""
    clear_screen()
    time.sleep(0.3)
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print('       WELCOME TO ITB JATINANGOR CAMPUS SHUTTLE TRACKING SYSTEM (LIVE)          ')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.4)
    print('\nPlease select an option below:')
    time.sleep(0.2)
    print('1. Check Shuttle Arrival (ETA)')
    time.sleep(0.2)
    print('2. View Live Route & Stop Table')
    time.sleep(0.2)
    print('3. Exit Program\n')
    time.sleep(0.2)
    return input('Enter menu number: ').strip()


def route_table():
    """Menampilkan tabel rute halte dan posisi shuttle saat ini."""
    print('\n========================= JATINANGOR SHUTTLE ROUTE =========================')
    print('_______________________ CIRCULAR CAMPUS LOOP (3.0 KM) ______________________')
    print('============================================================================')
    print('|| No || Stop Name       || Route Mark || Shuttle Status                  ||')
    print('============================================================================')

    for i in range(len(STOPS)):
        dist_away, eta = calculate_eta(shuttle_pos, STOP_POSITIONS[i], shuttle_speed)
        if eta > 10:
            status = f"ETA {eta:>4} mins (Walk Advised)"
        else:
            status = f"ETA {eta:>4} mins (Arriving Soon)"
        print(f"|| {i+1:<2} || {STOPS[i]:<15} || {STOP_POSITIONS[i]:>6.1f} km  || {status:<31} ||")
        time.sleep(0.08)

    print('============================================================================')
    print(f'Live Telemetry -> Bus: {SHUTTLE_ID} | Current Position: {shuttle_pos:.1f} km | Speed: {shuttle_speed} km/h')
    print('============================================================================')


def location_page():
    """Halaman pemilihan lokasi halte pengguna."""
    clear_screen()
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print('                          SELECT YOUR CURRENT LOCATION                      ')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.3)
    route_table()
    time.sleep(0.3)
    print('\nMAIN MENU > SELECT LOCATION')
    print('\nWhere are you currently waiting?')
    time.sleep(0.15)
    print('1. Entrance Gate')
    time.sleep(0.15)
    print('2. GKU 2')
    time.sleep(0.15)
    print('3. GKU 3')
    time.sleep(0.15)
    print('0. Back to Main Menu')
    time.sleep(0.2)

    choice = input('\nEnter number (1-3) or stop name (type 0 for Main Menu): ').strip().lower()
    return choice


def calculate_eta(bus_pos, target_pos, speed):
    """Menghitung jarak tempuh memutar (km) dan estimasi waktu tiba (menit)."""
    if target_pos >= bus_pos:
        distance = target_pos - bus_pos
    else:
        distance = (TOTAL_LOOP_KM - bus_pos) + target_pos

    eta_minutes = (distance / speed) * 60
    return round(distance, 2), round(eta_minutes, 1)


def result_page(stop_index):
    """Menampilkan hasil estimasi arrival dan rekomendasi jalan kaki jika > 10 menit."""
    stop_name = STOPS[stop_index]
    target_pos = STOP_POSITIONS[stop_index]
    distance, eta = calculate_eta(shuttle_pos, target_pos, shuttle_speed)

    # Simpan ke riwayat sesi
    advice_short = "Walk Recommended" if eta > 10 else "Wait at Stop"
    check_history.append(f"{stop_name} | Distance: {distance} km | ETA: {eta} mins ({advice_short})")

    clear_screen()
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print('                        SHUTTLE ARRIVAL ESTIMATE (ETA)                      ')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.3)
    print(f'\nMAIN MENU > {stop_name.upper()} > ARRIVAL INFO\n')
    time.sleep(0.2)
    print('============================================================================')
    print(f'  Active Shuttle    : {SHUTTLE_ID}')
    print(f'  Your Location     : {stop_name} (Mark {target_pos} km)')
    print(f'  Shuttle Position  : {shuttle_pos:.1f} km mark')
    print(f'  Remaining Distance: {distance} km')
    print(f'  Estimated Arrival : {eta} minutes')
    print('----------------------------------------------------------------------------')

    if eta > 10:
        print('  RECOMMENDATION    : Wait time is MORE than 10 minutes.')
        print('                      Walking to your destination is recommended!')
    else:
        print('  RECOMMENDATION    : Shuttle is arriving within 10 minutes.')
        print('                      Please wait at the bus stop shelter.')

    print('============================================================================')
    time.sleep(0.4)


def view_route_page():
    """Halaman khusus melihat tabel rute langsung tanpa memilih halte."""
    clear_screen()
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print('                       LIVE CAMPUS ROUTE & STOP STATUS                      ')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.3)
    route_table()
    input('\nPress Enter to return to Main Menu...')


# ==========================================
# PROGRAM UTAMA
# ==========================================
def main():
    while True:
        menu_choice = main_menu()

        while menu_choice not in ['1', '2', '3']:
            clear_screen()
            print('Invalid input!')
            time.sleep(0.8)
            print('Please enter 1, 2, or 3.')
            time.sleep(0.8)
            menu_choice = main_menu()

        if menu_choice == '3':
            break

        elif menu_choice == '2':
            view_route_page()

        elif menu_choice == '1':
            while True:
                loc_input = location_page()

                if loc_input in ['0', 'back', 'menu']:
                    break
                elif loc_input in ['1', 'entrance gate']:
                    stop_idx = 0
                elif loc_input in ['2', 'gku 2']:
                    stop