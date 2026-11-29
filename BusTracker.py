# ==========================================
# DATA: Route & Shuttle Info
# ==========================================
STOPS = ["Entrance Gate", "GKU 2", "GKU 3"]
STOP_POSITIONS = [0.0, 1.0, 2.5]  # Distance in km
TOTAL_ROUTE_KM = 3.0

shuttle_pos = 0.2     # Shuttle is currently 0.2 km past Entrance Gate
shuttle_speed = 12.0  # Speed in km/h


# ==========================================
# FUNCTIONS (def)
# ==========================================
def get_user_stop():
    print("\n=== ITB Shuttle Tracker ===")
    print("1. Entrance Gate")
    print("2. GKU 2")
    print("3. GKU 3")
    print("================\n0. Exit program")

    while True:
        choice = input("\nWhere are you? (0-3 or stop name): ").strip().lower()
        if choice in ["0", "exit program"]:
            return -1
        elif choice in ["1", "entrance gate"]:
            return 0
        elif choice in ["2", "gku 2"]:
            return 1
        elif choice in ["3", "gku 3"]:
            return 2
        print("Invalid input. Please enter 0, 1, 2, or 3.")


def calculate_eta(bus_pos, target_pos, speed):
    if target_pos >= bus_pos:
        distance = target_pos - bus_pos
    else:
        distance = (TOTAL_ROUTE_KM - bus_pos) + target_pos

    eta = (distance / speed) * 60
    return round(distance, 2), round(eta, 1)


def show_result(stop_name, distance, eta):
    print("\n--- Arrival Info ---")
    print(f"Location : {stop_name}")
    print(f"Distance : {distance} km")
    print(f"ETA      : {eta} mins")

    if eta > 10:
        print("Advice   : Wait time > 10 mins. Walking is recommended.")
    else:
        print("Advice   : Shuttle is close. Please wait at the stop.")
    print("--------------------")


# ==========================================
# MAIN PROGRAM
# ==========================================
def main():
    while True:
        stop_index = get_user_stop()

        if stop_index == -1:
            print("Goodbye!")
            break

        stop_name = STOPS[stop_index]
        target_pos = STOP_POSITIONS[stop_index]

        distance, eta = calculate_eta(shuttle_pos, target_pos, shuttle_speed)
        show_result(stop_name, distance, eta)

        back = input("\nBack to main menu? (y/n): ").strip().lower()
        if back != "y":
            print("Goodbye!")
            break


main()