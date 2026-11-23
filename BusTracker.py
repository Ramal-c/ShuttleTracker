
STOPS = ["Gerbang Utama", "Rektorat", "GKU", "Asrama"]
STOP_POSITIONS = [0.0, 0.5, 1.0, 1.5] 

GPS_PINGS = [
    {"bus": "ITB-01", "pos": 5.0, "speed": 15.0},   # Outside campus (No)
    {"bus": "ITB-01", "pos": 0.3, "speed": 15.0},   # Inside campus (Yes)
]

def collect_gps(ping_number):
    "Box 1: Collect shuttle GPS data."
    return GPS_PINGS[ping_number % len(GPS_PINGS)]


def within_geofence(pos):
    "Decision 1: Check if shuttle is within campus geofence (0.0 to 2.0 km)."
    return 0.0 <= pos <= 2.0


def find_next_stop(pos):
    "Box 2: Identify current position & next stop from route registry."
    for i in range(len(STOP_POSITIONS)):
        if STOP_POSITIONS[i] > pos:
            return STOPS[i], STOP_POSITIONS[i]
    return STOPS[0], STOP_POSITIONS[0]


def calculate_eta(bus_pos, stop_pos, speed):
    "Box 3: Calculate distance & estimate time of arrival (ETA in minutes)."
    distance = abs(stop_pos - bus_pos)
    eta = (distance / speed) * 60
    return round(distance, 2), round(eta, 1)


def display_dashboard(bus_id, bus_pos, next_stop, distance, eta):
    "Box 4 & 5: Update, store, and display live location & ETA."
    print("\n--- LIVE SHUTTLE DASHBOARD ---")
    print("Bus ID    :", bus_id)
    print("Position  :", bus_pos, "km mark")
    print("Next Stop :", next_stop, f"({distance} km away)")
    print("Est. ETA  :", eta, "minutes")
    print("--------------------------------\n")

def main():
    print("=== START ===")

    attempt = 0
    while True:
        gps = collect_gps(attempt)
        print(f"Checking GPS for {gps['bus']} at {gps['pos']} km...")

        if within_geofence(gps["pos"]):
            print("-> Within campus geofence: YES")
            break
        else:
            print("-> Within campus geofence: NO (Re-collecting...)\n")
            attempt += 1

    next_stop_name, next_stop_pos = find_next_stop(gps["pos"])
    distance, eta = calculate_eta(gps["pos"], next_stop_pos, gps["speed"])

    display_dashboard(gps["bus"], gps["pos"], next_stop_name, distance, eta)

    while True:
        print("Stops: 0 = Gerbang Utama, 1 = Rektorat, 2 = GKU, 3 = Asrama")
        choice = int(input("Select your nearest stop (0-3): "))

        selected_name = STOPS[choice]
        selected_pos = STOP_POSITIONS[choice]
        _, user_eta = calculate_eta(gps["pos"], selected_pos, gps["speed"])

        print(f"ETA to {selected_name}: {user_eta} minutes.")

        if user_eta <= 3.0:
            print("-> Is shuttle arriving soon? YES!")
            print(f"-> User prepares at {selected_name} bus stop.")
            break
        else:
            print("-> Is shuttle arriving soon? NO (> 3 mins).")
            again = input("Monitor ETA again (y) or choose alternative transport (n)? ")
            if again.lower() == "n":
                print("-> User chooses alternative transport.")
                break

    print("=== END ===")

main()