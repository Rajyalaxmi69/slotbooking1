import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="System",
    database="slot_booking"
)
cursor = db.cursor()
def display_slots():
    cursor.execute("select * from slots")
    slots = cursor.fetchall()
    print("\nAvailable Slots:")
    for slot in slots:
        status = "Booked" if slot[2] else "Available"
        print(f"{slot[0]}. {slot[1]} - {status}")
def book_slot():
    display_slots()
    slot_id = int(input("\nEnter Slot ID to book: "))
    name = input("Enter your name: ")
    cursor.execute("SELECT is_booked FROM slots WHERE id = %s", (slot_id,))
    result = cursor.fetchone()

    if result and not result[0]:
        cursor.execute(
            "INSERT INTO bookings (user_name, slot_id) VALUES (%s, %s)",
            (name, slot_id)
        )
        cursor.execute(
            "UPDATE slots SET is_booked = TRUE WHERE id = %s",
            (slot_id,)
        )

        db.commit()
        print("✅ Slot booked successfully!")
    else:
        print("❌ Slot already booked or invalid ID.")

def display_booked_slots():
    cursor.execute("""
        SELECT bookings.user_name, slots.time
        FROM bookings
        JOIN slots ON bookings.slot_id = slots.id
    """)

    bookings = cursor.fetchall()

    print("\nBooked Slots:")
    for booking in bookings:
        print(f"{booking[0]} booked {booking[1]}")

def main():
    while True:
        print("\n--- SLOT BOOKING SYSTEM ---")
        print("1. View Slots")
        print("2. Book Slot")
        print("3. View Booked Slots")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            display_slots()
        elif choice == "2":
            book_slot()
        elif choice == "3":
            display_booked_slots()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()




