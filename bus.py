import time
import os


def halaman_utama():
    os.system('cls')
    time.sleep(0.5)
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print('Selamat datang di program pemesanan shuttle antarkampus ITB (Ganesha-Jatinangor)')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(1)
    print('\nSilakan pilih opsi berikut:')
    time.sleep(0.5)
    print('1. Pesan Shuttle')
    time.sleep(0.5)
    print('2. Keluar Program\n')
    time.sleep(0.5)
    global opsi_1
    opsi_1 = input('Masukkan angka: ').replace(' ', '')


def identitas(N):
    global NIM
    global NIMZ
    global Nama
    global list_identitas
    Nama = [' ' for i in range(N)]
    NIM = [' ' for i in range(N)]
    for i in range(N):
        print(f'\nPenumpang ke-{i+1}')
        time.sleep(0.5)
        Nama[i] = input('Nama: ')
        NIM[i] = input('NIM : ').replace(' ', '')
        NIMZ.append(NIM[i])
        list_identitas.update({f"{NIM[i]}": f"{Nama[i]}"})


def tabel_jadwal(n):
    if (n == 'GNS/JTN'):
        os.system('cls')
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n              KONFIRMASI JADWAL\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        time.sleep(0.5)
        print("\n=============== TABEL JADWAL ===============")
        time.sleep(0.5)
        print("__________ RUTE GANESHA-JATINANGOR _________")
        time.sleep(0.5)
        print("============================================")
        time.sleep(0.5)
        print("|| Hari   || Waktu || Status              ||")
        time.sleep(0.5)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Senin  || 10:00 || Tersedia({database_nomor_kursi['Senin']['10:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 14:00 || Tersedia({database_nomor_kursi['Senin']['14:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 17:00 || Tersedia({database_nomor_kursi['Senin']['17:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Selasa || 10:00 || Tersedia({database_nomor_kursi['Selasa']['10:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 14:00 || Tersedia({database_nomor_kursi['Selasa']['14:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 17:00 || Tersedia({database_nomor_kursi['Selasa']['17:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Rabu   || 10:00 || Tersedia({database_nomor_kursi['Rabu']['10:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 14:00 || Tersedia({database_nomor_kursi['Rabu']['14:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 17:00 || Tersedia({database_nomor_kursi['Rabu']['17:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Kamis  || 10:00 || Tersedia({database_nomor_kursi['Kamis']['10:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 14:00 || Tersedia({database_nomor_kursi['Kamis']['14:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 17:00 || Tersedia({database_nomor_kursi['Kamis']['17:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Jumat  || 10:00 || Tersedia({database_nomor_kursi['Jumat']['10:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 14:00 || Tersedia({database_nomor_kursi['Jumat']['14:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 17:00 || Tersedia({database_nomor_kursi['Jumat']['17:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
    elif (n == 'JTN/GNS'):
        os.system('cls')
        print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n              KONFIRMASI JADWAL\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
        time.sleep(0.5)
        print("\n=============== TABEL JADWAL ===============")
        time.sleep(0.5)
        print("_________ RUTE JATINANGOR-GANESHA __________")
        time.sleep(0.5)
        print("============================================")
        time.sleep(0.05)
        print("|| Hari   || Waktu || Status              ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Senin  || 08:00 || Tersedia({database_nomor_kursi['Senin']['08:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 12:00 || Tersedia({database_nomor_kursi['Senin']['12:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 15:00 || Tersedia({database_nomor_kursi['Senin']['15:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Selasa || 08:00 || Tersedia({database_nomor_kursi['Selasa']['08:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 12:00 || Tersedia({database_nomor_kursi['Selasa']['12:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 15:00 || Tersedia({database_nomor_kursi['Selasa']['15:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Rabu   || 08:00 || Tersedia({database_nomor_kursi['Rabu']['08:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 12:00 || Tersedia({database_nomor_kursi['Rabu']['12:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 15:00 || Tersedia({database_nomor_kursi['Rabu']['15:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Kamis  || 08:00 || Tersedia({database_nomor_kursi['Kamis']['08:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 12:00 || Tersedia({database_nomor_kursi['Kamis']['12:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 15:00 || Tersedia({database_nomor_kursi['Kamis']['15:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)
        print(f"|| Jumat  || 08:00 || Tersedia({database_nomor_kursi['Jumat']['08:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 12:00 || Tersedia({database_nomor_kursi['Jumat']['12:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print(f"||        || 15:00 || Tersedia({database_nomor_kursi['Jumat']['15:00 WIB'][1]})        ||")
        time.sleep(0.05)
        print("============================================")
        time.sleep(0.05)


def halaman_jadwal_rute():
    os.system('cls')
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n              KONFIRMASI JADWAL\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.5)
    print('\nRUTE')
    time.sleep(0.5)
    print('\nPilih rute:')
    time.sleep(0.2)
    print('1. Ganesha-Jatinangor')
    time.sleep(0.2)
    print('2. Jatinangor-Ganesha')
    time.sleep(0.5)
    global rute
    rute = input('\nMasukkan angka (ketik 0 jika ingin mengubah data/identitas penumpang): ').replace(' ', '')


def jadwal_rute(n):
    global list_pesanan_rute
    global rute
    if (n == '1'):
        rute = 'GNS/JTN'
        list_pesanan_rute.append(rute)
    else:
        rute = 'JTN/GNS'
        list_pesanan_rute.append(rute)


def halaman_jadwal_hari():
    os.system('cls')
    tabel_jadwal(rute)
    time.sleep(0.5)
    print(f'\n{rute} > HARI')
    time.sleep(0.5)
    print('\nPilih hari:')
    time.sleep(0.2)
    print('1. Senin')
    time.sleep(0.2)
    print('2. Selasa')
    time.sleep(0.2)
    print('3. Rabu')
    time.sleep(0.2)
    print('4. Kamis')
    time.sleep(0.2)
    print('5. Jumat')
    time.sleep(0.5)
    global hari
    hari = input('\nMasukkan angka (ketik 0 jika ingin mengubah rute): ').replace(' ', '')


def jadwal_hari(n):
    global hari
    global list_pesanan_hari
    os.system('cls')
    if (n == '1'):
        hari = 'Senin'
        list_pesanan_hari.append(hari)
    elif (n == '2'):
        hari = 'Selasa'
        list_pesanan_hari.append(hari)
    elif (n == '3'):
        hari = 'Rabu'
        list_pesanan_hari.append(hari)
    elif (n == '4'):
        hari = 'Kamis'
        list_pesanan_hari.append(hari)
    else:
        hari = 'Jumat'
        list_pesanan_hari.append(hari)


def halaman_jadwal_jam():
    os.system('cls')
    global jam
    tabel_jadwal(rute)
    time.sleep(0.5)
    print(f'\n{rute} > {hari} > JAM')
    time.sleep(0.5)
    print('\nPilih jam keberangkatan:')
    time.sleep(0.2)
    if (rute == 'GNS/JTN'):
        print('1. 10:00 WIB')
        time.sleep(0.2)
        print('2. 14:00 WIB')
        time.sleep(0.2)
        print('3. 17:00 WIB')
        jam = input('\nMasukkan angka (ketik 0 jika ingin mengubah hari): ').replace(' ', '')
    else:
        print('1. 08:00 WIB')
        time.sleep(0.2)
        print('2. 12:00 WIB')
        time.sleep(0.2)
        print('3. 15:00 WIB')
        jam = input('\nMasukkan angka (ketik 0 jika ingin mengubah hari): ').replace(' ', '')


def jadwal_jam(n, m):
    global jam
    global list_pesanan_jam
    if (n == 'GNS/JTN'):
        if (m == '1'):
            jam = "10:00 WIB"
            list_pesanan_jam.append(jam)
        elif (m == '2'):
            jam = "14:00 WIB"
            list_pesanan_jam.append(jam)
        else:
            jam = "17:00 WIB"
            list_pesanan_jam.append(jam)
    else:
        if (m == '1'):
            jam = "08:00 WIB"
            list_pesanan_jam.append(jam)
        elif (m == '2'):
            jam = "12:00 WIB"
            list_pesanan_jam.append(jam)
        else:
            jam = "15:00 WIB"
            list_pesanan_jam.append(jam)


def halaman_nomor_kursi():
    os.system('cls')
    global shift
    global berapa_kursi
    global kursi_NIMZ
    shift = []
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~\n        NOMOR KURSI\n~~~~~~~~~~~~~~~~~~~~~~~~~~')
    time.sleep(0.5)
    print(' _______________ ')
    time.sleep(0.05)
    print('[     Supir     ]')
    time.sleep(0.05)
    print('|               |')
    cacah = 0
    for i in range(1, 31):
        if (i == database_nomor_kursi[f'{hari}'][f'{jam}'][0]):
            shift.append(i)
            for j in data_kursi_jadwal[i - 1]:
                time.sleep(0.05)
                cacah += 1
                if (cacah % 4 == 1):
                    print(f'| {j}', end='')
                elif (cacah % 4 == 2):
                    print(f' {j}   ', end='')
                elif (cacah % 4 == 3):
                    print(f'{j} ', end='')
                else:
                    print(f'{j} |')

    time.sleep(0.05)
    print('[_______________]')
    time.sleep(0.5)
    print(f'\n{rute} > {hari} > {jam}')
    time.sleep(0.5)


# MAIN FUNCTION STARTS HERE #

pesanan_keberapa = 0
count = 0
list_identitas = {}
database_nomor_kursi = {
    'Senin': {
        '08:00 WIB': [1, 16],
        '10:00 WIB': [2, 16],
        '12:00 WIB': [3, 16],
        '14:00 WIB': [4, 16],
        '15:00 WIB': [5, 16],
        '17:00 WIB': [6, 16]
    },
    'Selasa': {
        '08:00 WIB': [7, 16],
        '10:00 WIB': [8, 16],
        '12:00 WIB': [9, 16],
        '14:00 WIB': [10, 16],
        '15:00 WIB': [11, 16],
        '17:00 WIB': [12, 16]
    },
    'Rabu': {
        '08:00 WIB': [12, 16],
        '10:00 WIB': [14, 16],
        '12:00 WIB': [15, 16],
        '14:00 WIB': [16, 16],
        '15:00 WIB': [17, 16],
        '17:00 WIB': [18, 16]
    },
    'Kamis': {
        '08:00 WIB': [19, 16],
        '10:00 WIB': [20, 16],
        '12:00 WIB': [21, 16],
        '14:00 WIB': [22, 16],
        '15:00 WIB': [23, 16],
        '17:00 WIB': [24, 16]
    },
    'Jumat': {
        '08:00 WIB': [25, 16],
        '10:00 WIB': [26, 16],
        '12:00 WIB': [27, 16],
        '14:00 WIB': [28, 16],
        '15:00 WIB': [29, 16],
        '17:00 WIB': [30, 16]
    }
}
pilihan_nomor_kursi = [
    'A1', 'A2', 'A3', 'A4',
    'B1', 'B2', 'B3', 'B4',
    'C1', 'C2', 'C3', 'C4',
    'D1', 'D2', 'D3', 'D4'
]
data_kursi_jadwal = [[j for j in pilihan_nomor_kursi] for i in range(30)]
list_pesanan = []
kursi_NIMZ = [[] for i in range(30)]
NIMZ = []

while True:
    halaman_utama()
    while (opsi_1 != '1' and opsi_1 != '2'):
        os.system('cls')
        print('Input tidak valid')
        time.sleep(1)
        print('Silakan coba lagi!')
        time.sleep(1)
        halaman_utama()
    if (opsi_1 == '2'):
        break
    elif (opsi_1 == '1'):
        while True:
            os.system('cls')
            print('~~~~~~~~~~~~~~~~~~~~~~~~~~\n   KONFIRMASI IDENTITAS\n~~~~~~~~~~~~~~~~~~~~~~~~~~')
            time.sleep(0.5)
            jumlah_penumpang = int(input('\nMasukkan jumlah penumpang: '))
            if (jumlah_penumpang < 1):
                os.system('cls')
                print('Input tidak valid')
                time.sleep(1)
                print('Silakan coba lagi!')
                time.sleep(1)
                continue
            else:
                identitas(jumlah_penumpang)
                while True:
                    list_pesanan_rute = []
                    halaman_jadwal_rute()
                    pilihan_rute = ['0', '1', '2']
                    while (rute not in pilihan_rute):
                        os.system('cls')
                        print('Input tidak valid')
                        time.sleep(1)
                        print('Silakan coba lagi!')
                        time.sleep(1)
                        halaman_jadwal_rute()
                    if (rute == '0'):
                        count = 0
                        break
                    else:
                        jadwal_rute(rute)
                        while True:
                            list_pesanan_hari = []
                            halaman_jadwal_hari()
                            pilihan_hari = ['0', '1', '2', '3', '4', '5']
                            while (hari not in pilihan_hari):
                                os.system('cls')
                                print('Input tidak valid')
                                time.sleep(1)
                                print('Silakan coba lagi!')
                                time.sleep(1)
                                halaman_jadwal_hari()
                            if (hari == '0'):
                                list_pesanan_rute.pop()
                                break
                            else:
                                jadwal_hari(hari)
                                while True:
                                    list_pesanan_jam = []
                                    halaman_jadwal_jam()
                                    pilihan_jam = ['0', '1', '2', '3']
                                    while (jam not in pilihan_jam):
                                        os.system('cls')
                                        print('Input tidak valid')
                                        time.sleep(1)
                                        print('Silakan coba lagi!')
                                        time.sleep(1)
                                        halaman_jadwal_jam()
                                    if (jam == '0'):
                                        list_pesanan_hari.pop()
                                        break
                                    else:
                                        jadwal_jam(rute, jam)
                                        while (count < jumlah_penumpang):
                                            halaman_nomor_kursi()
                                            berapa_kursi = int(input('\nMasukkan jumlah kursi yang ingin dipesan pada jadwal ini (ketik 0 jika ingin mengubah jam keberangkatan): '))
                                            while (berapa_kursi > (jumlah_penumpang - count)):
                                                print('Maaf, jumlah kursi tidak bisa melebihi jumlah penumpang')
                                                time.sleep(1)
                                                berapa_kursi = int(input('\nMasukkan jumlah kursi yang ingin dipesan pada jadwal ini (ketik 0 jika ingin mengubah jam keberangkatan): '))
                                            if (berapa_kursi == 0):
                                                list_pesanan_jam.pop()
                                                break
                                            else:
                                                count += berapa_kursi
                                                for i in range(berapa_kursi):
                                                    nomor_kursi = input('\nMasukkan nomor kursi: ').replace(' ', '').upper()
                                                    kursi_NIM = ['0' for i in range(berapa_kursi)]
                                                    while (nomor_kursi not in data_kursi_jadwal[shift[pesanan_keberapa] - 1]):
                                                        print('\nMaaf, nomor kursi tidak tersedia/sudah dipesan \nMohon menuliskan nomor lain')
                                                        time.sleep(0.5)
                                                        nomor_kursi = input('\nMasukkan nomor kursi: ').replace(' ', '').upper()
                                                    kursi_NIM[i] = input('Masukkan NIM pemesan: ').replace(' ', '')
                                                    while (kursi_NIM[i] in kursi_NIMZ[shift[pesanan_keberapa] - 1]):
                                                        print('Maaf, NIM tersebut sudah melakukan pembelian')
                                                        time.sleep(0.5)
                                                        kursi_NIM[i] = input('\nMasukkan NIM pemesan: ').replace(' ', '')
                                                    while (kursi_NIM[i] not in NIMZ):
                                                        print('Maaf, NIM tidak terdaftar')
                                                        time.sleep(0.5)
                                                        kursi_NIM[i] = input('\nMasukkan NIM pemesan: ').replace(' ', '')
                                                    print(f"Kursi terdaftar atas nama {list_identitas[kursi_NIM[i]]}")
                                                    kursi_NIMZ[shift[pesanan_keberapa] - 1].append(kursi_NIM[i])
                                                    for j in range(16):
                                                        if (data_kursi_jadwal[shift[pesanan_keberapa] - 1][j] == nomor_kursi):
                                                            data_kursi_jadwal[shift[pesanan_keberapa] - 1][j] = '**'
                                                    list_pesanan.append(f"{list_identitas[kursi_NIM[i]]} - {rute}-{hari}-{jam}-{nomor_kursi}")
                                                database_nomor_kursi[f'{hari}'][f'{jam}'][1] -= berapa_kursi
                                                time.sleep(1)
                                                print('\n\nTerima Kasih sudah memesan!')
                                                time.sleep(3)
                                                if (count != jumlah_penumpang):
                                                    print(f'\nMasih ada {jumlah_penumpang - count} penumpang yang belum memesan kursi')
                                                    time.sleep(3)
                                                    break
                                        if (berapa_kursi == 0):
                                            continue
                                        break
                                if (jam == '0'):
                                    continue
                                break
                        if (hari == '0'):
                            continue
                        if (count != jumlah_penumpang):
                            continue
                        else:
                            break
                if (rute == '0'):
                    continue
                count = 0
                NIMZ = []
                break

os.system('cls')
print('Terima Kasih telah menggunakan jasa kami!')
time.sleep(1)
print('Berikut riwayat pemesanan Anda:\n')
time.sleep(1)
for i in range(len(list_pesanan)):
    print(f'{i+1}. {list_pesanan[i]}')
time.sleep(1)
print()
time.sleep(2)