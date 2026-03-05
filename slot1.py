import mysql.connector

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="pavani@9876",
    database="slot_booking"
)

cursor = db.cursor()

# 1. View available slots
def view_slots():
    cursor.execute("SELECT * FROM slots")
    result = cursor.fetchall()

    print("\nSlots:")
    for row in result:
        print(row)


# 2. Book slot
def book_slot():
    slot_id = int(input("Enter slot id: "))
    name = input("Enter your name: ")

    cursor.execute("SELECT status FROM slots WHERE id=%s", (slot_id,))
    status = cursor.fetchone()

    if status[0] == "available":
        cursor.execute(
            "UPDATE slots SET status='booked', user_name=%s WHERE id=%s",
            (name, slot_id)
        )
        db.commit()
        print("Slot booked successfully")
    else:
        print("Slot already booked")


# 3. Show booked slots
def booked_slots():
    cursor.execute("SELECT * FROM slots WHERE status='booked'")
    result = cursor.fetchall()

    print("\nBooked Slots:")
    for row in result:
        print(row)


# Menu
while True:

    print("\n1.View Slots")
    print("2.Book Slot")
    print("3.View Booked Slots")
    print("4.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        view_slots()

    elif choice == "2":
        book_slot()

    elif choice == "3":
        booked_slots()

    elif choice == "4":
        break

    else:
        print("Invalid choice")
