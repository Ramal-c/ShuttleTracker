import random

STOPS = ["Entrance Gate", "GKU 2", "GKU 3"]
STOP_MARKS = [0.0, 2.5, 5.5]
TOTAL_LOOP_MINS = 8.0     

session_history = []

def display_main_menu():
    """Menampilkan Main Menu utama dengan 3 pilihan."""
    print("\n================================================================================")
    print("                      Welcome to Shuttle Assistant Program                      ")
    print("================================================================================")
    print("\nMain Menu:")
    print("  1. Start the Program")
    print("  2. About Shuttle ITB Jatinangor")
    print("  3. Exit Program")

    while True:
        choice = input("\nSelect an option (1, 2, or 3): ").strip()
        if choice == "1" or choice == "2" or choice == "3":
            return choice
        print("Invalid input. Please enter 1, 2, or 3.")

def display_about_page():
    """Menampilkan penjelasan program dalam satu paragraf."""
    print("\n================================================================================")
    print("                          ABOUT SHUTTLE ITB JATINANGOR                          ")
    print("================================================================================")
    print("\n  This program detects and tracks 1 active campus shuttle operating along the")
    print("  ITB Jatinangor circular route (Entrance Gate -> GKU 2 -> GKU 3) to help ITB")
    print("  students decide whether it is better to walk or take the shuttle based on")
    print("  real-time arrival estimates, suggesting the shuttle if it arrives within")
    print("  5 minutes, and recommending walking if the wait time exceeds 5 minutes.")
    print("\n================================================================================")
    input("\nPress Enter to return to Main Menu...")

def get_user_location():
    """Menampilkan rute 1 garis dan meminta input lokasi halte pengguna."""
    print("\n================================================================================")
    print("                          SELECT YOUR CURRENT LOCATION                          ")
    print("================================================================================")
    print("\n  Route : [Entrance Gate] ---> [GKU 2] ---> [GKU 3] ---> [Entrance Gate]\n")
    print("================================================================================")
    print("\nWhere are you currently located?")
    print("  1. Entrance Gate")
    print("  2. GKU 2")
    print("  3. GKU 3")
    print("  0. Back to Main Menu")

    while True:
        user_input = input("\nEnter your location (Entrance Gate / GKU 2 / GKU 3 or 0-3): ").strip().lower()

        if user_input == "0" or user_input == "back":
            return -1
        elif user_input == "1" or user_input == "entrance gate":
            return 0
        elif user_input == "2" or user_input == "gku 2":
            return 1
        elif user_input == "3" or user_input == "gku 3":
            return 2
        else:
            print("Invalid input. Please enter Entrance Gate, GKU 2, GKU 3, or 0 to go back.")


def get_bus_nearest_stop(bus_pos):
    """Mencari halte yang posisinya paling dekat dengan bus saat ini."""
    nearest_stop = STOPS[0]
    shortest_diff = 999.0

    for i in range(len(STOPS)):
        direct_diff = abs(STOP_MARKS[i] - bus_pos)
        wrap_diff = TOTAL_LOOP_MINS - direct_diff

        if direct_diff < wrap_diff:
            actual_diff = direct_diff
        else:
            actual_diff = wrap_diff

        if actual_diff < shortest_diff:
            shortest_diff = actual_diff
            nearest_stop = STOPS[i]

    return nearest_stop


def get_bus_next_stop_info(bus_pos):
    """Menentukan halte tujuan berikutnya (next stop) dan estimasi waktu tiba bus ke sana."""
    if bus_pos >= 0.0 and bus_pos < 2.5:
        next_stop = "GKU 2"
        next_stop_mark = 2.5
        eta_to_next = round(next_stop_mark - bus_pos, 1)
    elif bus_pos >= 2.5 and bus_pos < 5.5:
        next_stop = "GKU 3"
        next_stop_mark = 5.5
        eta_to_next = round(next_stop_mark - bus_pos, 1)
    else:
        next_stop = "Entrance Gate"
        next_stop_mark = 0.0
        eta_to_next = round(TOTAL_LOOP_MINS - bus_pos, 1)

    return next_stop, next_stop_mark, eta_to_next


def calculate_travel_between_stops(from_mark, to_mark):
    """Menghitung waktu tempuh shuttle dari satu halte ke halte tujuan."""
    if to_mark >= from_mark:
        return round(to_mark - from_mark, 1)
    else:
        return round((TOTAL_LOOP_MINS - from_mark) + to_mark, 1)


def display_simulation_output(user_stop_idx, bus_pos):
    """Menghitung dan menampilkan estimasi waktu tiba shuttle serta saran jalan kaki."""
    user_stop_name = STOPS[user_stop_idx]
    user_stop_mark = STOP_MARKS[user_stop_idx]

    bus_nearest_stop = get_bus_nearest_stop(bus_pos)
    next_stop_name, next_stop_mark, eta_to_next_stop = get_bus_next_stop_info(bus_pos)
    eta_next_to_user = calculate_travel_between_stops(next_stop_mark, user_stop_mark)
    total_eta_to_user = round(eta_to_next_stop + eta_next_to_user, 1)

    if total_eta_to_user > 5.0:
        status_note = "Better to Walk (> 5 mins)"
    else:
        status_note = "Take Shuttle (<= 5 mins)"

    session_history.append(
        f"Your Stop: {user_stop_name} | Bus Near: {bus_nearest_stop} -> Next: {next_stop_name} ({eta_to_next_stop}m) | Total ETA: {total_eta_to_user}m ({status_note})"
    )

    print("\n================================================================================")
    print("                        SHUTTLE ARRIVAL ESTIMATE (LIVE)                         ")
    print("================================================================================")
    print("\n  Route : [Entrance Gate] ---> [GKU 2] ---> [GKU 3] ---> [Entrance Gate]")
    print("--------------------------------------------------------------------------------")
    print(f"  Your Location                 : {user_stop_name}")
    print("--------------------------------------------------------------------------------")

    print("\n[LIVE SHUTTLE STATUS]")
    print(f"  1. Bus is Currently Near      : {bus_nearest_stop}")
    print(f"  2. Bus Next Stop              : {next_stop_name}")
    print(f"  3. ETA to Bus Next Stop       : {eta_to_next_stop} minutes")

    print("\n[ESTIMATED ARRIVAL TO YOUR STOP]")
    print(f"  4. Time ({next_stop_name} -> {user_stop_name}) : {eta_next_to_user} minutes")
    print(f"  5. Total ETA to {user_stop_name} : {total_eta_to_user} minutes")
    print("--------------------------------------------------------------------------------")

    if total_eta_to_user > 5.0:
        print("  RECOMMENDATION                : Total arrival time is MORE than 5 minutes.")
        print("                                  It is better to WALK to your destination.")
    else:
        print("  RECOMMENDATION                : Shuttle will arrive within 5 minutes.")
        print(f"                                  Better to take the SHUTTLE at {user_stop_name}.")

    print("================================================================================")

def main():
    while True:
        menu_choice = display_main_menu()

        if menu_choice == "3":
            break

        elif menu_choice == "2":
            display_about_page()

        elif menu_choice == "1":
            while True:
                user_stop_idx = get_user_location()
                if user_stop_idx == -1:
                    break

                live_bus_pos = round(random.uniform(0.1, 7.9), 1)
                display_simulation_output(user_stop_idx, live_bus_pos)

                print("\nNext Action:")
                print("  1. Check Another Location")
                print("  0. Back to Main Menu")
                next_action = input("\nSelect an option (1 or 0): ").strip()
                if next_action == "0":
                    break

    print("\n================================================================================")
    print("                Thank you for using Shuttle Assistant Program!                  ")
    print("================================================================================")
    if len(session_history) > 0:
        print("\nSession Summary:")
        for i in range(len(session_history)):
            print(f"  {i + 1}. {session_history[i]}")
    print()


main()