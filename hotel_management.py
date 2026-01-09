import os

FILENAME = "hotel_data.txt"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")



def load_data():
    guests = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 5:
                    guests.append({
                        "id": data[0],
                        "name": data[1],
                        "room": data[2],
                        "check_in": data[3],
                        "check_out": data[4]
                    })
    except FileNotFoundError:
        pass
    return guests


def save_data(guests):
    with open(FILENAME, "w") as file:
        for g in guests:
            file.write(
                f"{g['id']},{g['name']},{g['room']},{g['check_in']},{g['check_out']}\n"
            )



def check_in(guests):
    clear_screen()
    print("=" * 45)
    print("           GUEST CHECK-IN")
    print("=" * 45)

    gid = input("Guest ID         : ").strip()
    name = input("Guest Name       : ").strip()
    room = input("Room Number      : ").strip()
    check_in_date = input("Check-in Date    : ").strip()
    check_out_date = input("Check-out Date   : ").strip()

    if not gid or not name or not room or not check_in_date or not check_out_date:
        print("\n All fields are mandatory!")
        pause()
        return

    for g in guests:
        if g["room"] == room:
            print("\n Room already occupied!")
            print(f"➡ Available after: {g['check_out']}")
            pause()
            return

    guests.append({
        "id": gid,
        "name": name,
        "room": room,
        "check_in": check_in_date,
        "check_out": check_out_date
    })

    save_data(guests)
    print("\nGuest Checked-In Successfully")
    pause()


def view_guests(guests):
    clear_screen()
    print("=" * 75)
    print("                    CURRENT GUEST LIST")
    print("=" * 75)

    if not guests:
        print("No guests currently checked in.")
    else:
        print(f"{'ID':<8}{'Name':<20}{'Room':<8}{'Check-in':<15}{'Check-out'}")
        print("-" * 75)
        for g in guests:
            print(
                f"{g['id']:<8}{g['name']:<20}{g['room']:<8}{g['check_in']:<15}{g['check_out']}"
            )

    pause()


def update_guest(guests):
    clear_screen()
    print("=" * 45)
    print("        UPDATE GUEST DETAILS")
    print("=" * 45)

    gid = input("Enter Guest ID: ").strip()

    for g in guests:
        if g["id"] == gid:
            while True:
                clear_screen()
                print("=" * 45)
                print("        UPDATE OPTIONS")
                print("=" * 45)
                print("1. Update Name")
                print("2. Update Check-in Date")
                print("3. Update Check-out Date")
                print("4. Update Room Number")
                print("5. Update All Details")
                print("=" * 45)

                choice = input("Enter choice: ").strip()

                if choice == "1":
                    new_name = input("Enter New Name: ").strip()
                    if new_name:
                        g["name"] = new_name

                elif choice == "2":
                    new_ci = input("Enter New Check-in Date: ").strip()
                    if new_ci:
                        g["check_in"] = new_ci

                elif choice == "3":
                    new_co = input("Enter New Check-out Date: ").strip()
                    if new_co:
                        g["check_out"] = new_co

                elif choice == "4":
                    new_room = input("Enter New Room Number: ").strip()
                    for other in guests:
                        if other["room"] == new_room and other != g:
                            print("\n Room already occupied!")
                            pause()
                            return
                    if new_room:
                        g["room"] = new_room

                elif choice == "5":
                    name = input("New Name        : ").strip()
                    room = input("New Room Number : ").strip()
                    ci = input("New Check-in    : ").strip()
                    co = input("New Check-out   : ").strip()

                    if not name or not room or not ci or not co:
                        print("\n All fields required!")
                        pause()
                        continue

                    for other in guests:
                        if other["room"] == room and other != g:
                            print("\n Room already occupied!")
                            pause()
                            return

                    g["name"] = name
                    g["room"] = room
                    g["check_in"] = ci
                    g["check_out"] = co

                else:
                    print("\n Invalid Choice")
                    pause()
                    continue

                save_data(guests)
                print("\n Details Updated Successfully")

                again = input("Do you want to update anything else? (y/n): ").strip().lower()
                if again != "y":
                    pause()
                    return

    print("\n Guest Not Found")
    pause()


def check_out(guests):
    clear_screen()
    print("=" * 45)
    print("           GUEST CHECK-OUT")
    print("=" * 45)

    gid = input("Enter Guest ID: ").strip()

    for g in guests:
        if g["id"] == gid:
            guests.remove(g)
            save_data(guests)
            print("\n Guest Checked-Out Successfully")
            pause()
            return

    print("\n Guest Not Found")
    pause()


def clear_guest_list(guests):
    clear_screen()
    print("=" * 45)
    print("           CLEAR GUEST LIST")
    print("=" * 45)

    confirm = input("Are you sure? (yes/no): ").strip().lower()
    if confirm == "yes":
        guests.clear()
        open(FILENAME, "w").close()
        print("\n Guest list cleared")
    else:
        print("\n Operation cancelled")

    pause()

# -------- Main Menu --------

def main():
    guests = load_data()

    while True:
        clear_screen()
        print("=" * 45)
        print("   HOTEL GUEST MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Check-In Guest")
        print("2. View Guests")
        print("3. Update Guest Details")
        print("4. Check-Out Guest")
        print("5. Exit")
        print("6. Clear Guest List")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if not choice.isdigit():
            continue

        if choice == "1":
            check_in(guests)
        elif choice == "2":
            view_guests(guests)
        elif choice == "3":
            update_guest(guests)
        elif choice == "4":
            check_out(guests)
        elif choice == "5":
            clear_screen()
            print("Thank you for using the system ")
            break
        elif choice == "6":
            clear_guest_list(guests)

# -------- Program Start --------

main()
