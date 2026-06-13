import os

file_path = "hotel_rooms.txt"

def load_rooms():
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            rooms = f.readlines()
        return [room.strip() for room in rooms]
    else:
        return [f"room{i+1}-available" for i in range(100)]

def save_rooms(rooms):
    with open(file_path, 'w') as f:
        for room in rooms:
            f.write(room + "\n")

def display_all_rooms(rooms):
    for room in rooms:
        print(room)

def display_available_rooms(rooms):
    for room in rooms:
        if "available" in room:
            print(room)

def display_occupied_rooms(rooms):
    for room in rooms:
        if "available" not in room:
            print(room)

def reserve_room(rooms):
    try:
        room_number = int(input("Enter room number : "))

        if room_number < 1 or room_number > 100:
            print("Invalid room number.")
            return

        current_room = rooms[room_number - 1]

        if "available" not in current_room:
            print("Room is already reserved.")
            change = input("Do you want to change the guest? (y/n): ")

            if change.lower() != "y":
                return

        guest_name = input("Enter guest name: ")
        rooms[room_number - 1] = f"room{room_number}-{guest_name}"

        print("Room updated successfully.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    rooms = load_rooms()

    while True:
        print("\n--- Hotel Menu ---")
        print("1. Show all rooms")
        print("2. Show available rooms")
        print("3. Show occupied rooms")
        print("4. Reserve a room")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            display_all_rooms(rooms)
        elif choice == "2":
            display_available_rooms(rooms)
        elif choice == "3":
            display_occupied_rooms(rooms)
        elif choice == "4":
            reserve_room(rooms)
        elif choice == "5":
            save_rooms(rooms)
            print("Data saved. Exiting program.")
            break
        else:
            print("Invalid choice.")

main()