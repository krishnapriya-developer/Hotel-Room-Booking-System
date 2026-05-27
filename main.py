from tkinter import *
from db_connection import connect_db

root = Tk()
root.title("Hotel Room Booking System")
root.geometry("500x400")

Label(root, text="Hotel Room Booking System",
      font=("Arial", 18, "bold")).pack(pady=20)

def add_customer():
    win = Toplevel(root)
    win.title("Add Customer")
    win.geometry("350x300")

    Label(win, text="Name").pack()
    name = Entry(win)
    name.pack()

    Label(win, text="Phone").pack()
    phone = Entry(win)
    phone.pack()

    Label(win, text="Email").pack()
    email = Entry(win)
    email.pack()

    def save():
        db = connect_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO customers (name, phone, email) VALUES (%s,%s,%s)",
            (name.get(), phone.get(), email.get())
        )
        db.commit()
        db.close()
        win.destroy()

    Button(win, text="Save", command=save).pack(pady=10)

def book_room():
    win = Toplevel(root)
    win.title("Book Room")
    win.geometry("350x350")

    Label(win, text="Customer ID").pack()
    cust = Entry(win)
    cust.pack()

    Label(win, text="Room ID").pack()
    room = Entry(win)
    room.pack()

    Label(win, text="Check-in (YYYY-MM-DD)").pack()
    checkin = Entry(win)
    checkin.pack()

    Label(win, text="Check-out (YYYY-MM-DD)").pack()
    checkout = Entry(win)
    checkout.pack()

    def confirm():
        db = connect_db()
        cur = db.cursor()

        cur.execute(
            "INSERT INTO bookings (customer_id, room_id, check_in, check_out) VALUES (%s,%s,%s,%s)",
            (cust.get(), room.get(), checkin.get(), checkout.get())
        )

        cur.execute(
            "UPDATE rooms SET status='Booked' WHERE room_id=%s",
            (room.get(),)
        )

        db.commit()
        db.close()
        win.destroy()

    Button(win, text="Confirm Booking", command=confirm).pack(pady=10)

def view_bookings():
    win = Toplevel(root)
    win.title("All Bookings")
    win.geometry("500x300")

    db = connect_db()
    cur = db.cursor()

    cur.execute("""
        SELECT b.booking_id, c.name, r.room_number, b.check_in, b.check_out
        FROM bookings b
        JOIN customers c ON b.customer_id = c.customer_id
        JOIN rooms r ON b.room_id = r.room_id
    """)

    for row in cur.fetchall():
        Label(win, text=row).pack()

    db.close()

Button(root, text="Add Customer", width=25, command=add_customer).pack(pady=10)
Button(root, text="Book Room", width=25, command=book_room).pack(pady=10)
Button(root, text="View Bookings", width=25, command=view_bookings).pack(pady=10)

root.mainloop()

