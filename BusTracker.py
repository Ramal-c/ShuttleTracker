import os
import random


# ==========================================
# CAMPUS CIRCULAR ROUTE DATA (SCALED FOR ITB JATINANGOR)
# ==========================================
STOPS = ["Entrance Gate", "GKU 2", "GKU 3"]
STOP_MARKS = [0.0, 2.5, 5.5]      # Travel time marks along the loop (minutes)
TOTAL_LOOP_MINS = 8.0             # Total duration for 1 full circular loop (minutes)

session_history = []


# ==========================================
# HELPER FUNCTIONS (def)
# ==========================================
def clear_screen():
    """Clears the terminal screen across macOS, Linux, and Windows."""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_main_menu():
    """
    MAIN MENU:
    Displays the single-line route and provides 2 options:
    1. Start / Calculate Shuttle Arrival Estimate
    2. Exit Program
    """
    clear_screen()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("                 ITB JATINANGOR SHUTTLE TRACKING SIMULATION                     ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\n  Route : [Entrance Gate] ---> [GKU 2] ---> [GKU 3] ---> [Entrance Gate]\n")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\nMain Menu:")
    print("  1. Check Shuttle Arrival Estimate")
    print("  2. Exit Program")

    while True:
        choice = input("\nSelect an option (1 or 2): ").strip()
        if choice in ["1", "2"]:
            return choice
        print("Invalid input. Please enter 1 or 2.")


def get_user_location():
    """
    INPUT STAGE:
    Prompts the user to input their current stop location.
    """
    clear_screen()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("                          SELECT YOUR CURRENT LOCATION                          ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\n  Route : [Entrance Gate] ---> [GKU 2] ---> [GKU 3] ---> [Entrance Gate]\n")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("\nWhere are you currently located?")
    print("  1. Entrance Gate")
    print("  2. GKU 2")
    print("  3. GKU 3")
    print("  0. Back to Main Menu")

    while True:
        user_input = input("\nEnter your location (Entrance Gate / GKU 2 / GKU 3 or 0-3): ").strip().lower()

        if user_input in ["0", "back"]:
            return -1
        elif user_input in ["1", "entrance gate"]:
            return STOPS.index("Entrance Gate")
        elif user_input in ["2", "gku 2"]:
            return STOPS.index("GKU 2")
        elif user_input in ["3", "gku 3"]:
            return STOPS.index("GKU 3")
        else:
            print("Invalid input. Please enter Entrance Gate, GKU 2, GKU 3, or 0 to go back.")


def get_bus_nearest_stop(bus_pos):
    """Finds which bus stop is currently closest to the shuttle's live position."""
    nearest_stop = STOPS[0]
    shortest_diff = float("inf")

    for i in range(len(STOPS)):
        direct_diff = abs(STOP_MARKS[i] - bus_pos)
        wrap_diff = TOTAL_LOOP_MINS - direct_diff
        actual_diff = min(direct_diff, wrap_diff)

        if actual_diff < shortest_diff:
            shortest_diff = actual_diff
            nearest_stop = STOPS[i]

    return nearest_stop


def get_bus_next_stop_info(bus_pos):
    """
    Identifies the shuttle's next stop on the circular route and
    calculates the ETA (minutes) to reach that next stop.
    """
    if 0.0 <= bus_pos < 2.5:
        next_stop = "GKU 2"
        next_stop_mark = 2.5
        eta_to_next = round(next_stop_mark - bus_pos, 1)
    elif 2.5 <= bus_pos < 5.5:
        next_stop = "GKU 3"
        next_stop_mark = 5.5
        eta_to_next = round(next_stop_mark - bus_pos, 1)
    else:
        next_stop = "Entrance Gate"
        next_stop_mark = 0.0
        eta_to_next = round(TOTAL_LOOP_MINS - bus_pos, 1)

    return next_stop, next_stop_mark, eta_to_next


def calculate_travel_between_stops(from_mark, to_mark):
    """Calculates shuttle travel time (minutes) from one stop to another along the loop."""
    if to_mark >= from_mark:
        return round(to_mark - from_mark, 1)
    else:
        return round((TOTAL_LOOP_MINS - from_mark) + to_mark, 1)


def display_simulation_output(user_stop_idx, bus_pos):
    """
    PROCESS & OUTPUT STAGE:
    Calculates and displays the shuttle's nearest stop, next stop, ETA to next stop,
    travel time from next stop to the user's stop, total ETA, and 5-minute threshold advice.
    """
    user_stop_name = STOPS[user_stop_idx]
    user_stop_mark = STOP_MARKS[user_stop_idx]

    # Process shuttle telemetry & ETAs
    bus_nearest_stop = get_bus_nearest_stop(bus_pos)
    next_stop_name, next_stop_mark, eta_to_next_stop = get_bus_next_stop_info(bus_pos)
    eta_next_to_user = calculate_travel_between_stops(next_stop_mark, user_stop_mark)
    total_eta_to_user = round(eta_to_next_stop + eta_next_to_user, 1)

    status_note = "Better to Walk (> 5 mins)" if total_eta_to_user > 5.0 else "Take Shuttle (<= 5 mins)"
    session_history.append(
        f"Your Stop: {user_stop_name} | Bus Near: {bus_nearest_stop} -> Next: {next_stop_name} ({eta_to_next_stop}m) | Total ETA: {total_eta_to_user}m ({status_note})"
    )

    clear_screen()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("                        SHUTTLE ARRIVAL ESTIMATE (LIVE)                         ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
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
    print(f"  5. Total ETA to {user_stop_name:<13} : {total_eta_to_user} minutes")
    print("--------------------------------------------------------------------------------")

    if total_eta_to_user > 5.0:
        print("  RECOMMENDATION                : Total arrival time is MORE than 5 minutes.")
        print("                                  It is better to WALK to your destination.")
    else:
        print("  RECOMMENDATION                : Shuttle will arrive within 5 minutes.")
        print(f"                                  Better to take the SHUTTLE at {user_stop_name}.")

    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


# ==========================================
# MAIN SIMULATION LOOP
# ==========================================
def main():
    while True:
        menu_choice = display_main_menu()

        # Option 2: Exit Program
        if menu_choice == "2":
            break

        # Option 1: Start Estimation Program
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

    clear_screen()
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("                 Thank you for using ITB Shuttle Tracker!                       ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    if session_history:
        print("\nSession Summary:")
        for idx, record in enumerate(session_history, start=1):
            print(f"  {idx}. {record}")
    print()


main()