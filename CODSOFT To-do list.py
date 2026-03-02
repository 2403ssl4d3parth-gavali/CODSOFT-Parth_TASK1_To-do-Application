from tkinter import *
from tkinter import messagebox
import sqlite3 as db

def save_item():
    text_value = input_box.get()
    if text_value.strip() == "":
        messagebox.showwarning("Warning", "Please enter something.")
    else:
        item_collection.append(text_value)
        db_cursor.execute("INSERT INTO mytasks VALUES (?)", (text_value,))
        refresh_display()
        input_box.delete(0, END)

def refresh_display():
    wipe_display()
    for element in item_collection:
        display_box.insert(END, element)

def remove_selected():
    try:
        chosen = display_box.get(display_box.curselection())
        if chosen in item_collection:
            item_collection.remove(chosen)
            db_cursor.execute("DELETE FROM mytasks WHERE work = ?", (chosen,))
            refresh_display()
    except:
        messagebox.showerror("Error", "Select an item first.")

def remove_everything():
    confirm = messagebox.askyesno("Confirm", "Clear entire list?")
    if confirm:
        item_collection.clear()
        db_cursor.execute("DELETE FROM mytasks")
        refresh_display()

def wipe_display():
    display_box.delete(0, END)

def shutdown_app():
    print(item_collection)
    main_window.destroy()

def load_data():
    item_collection.clear()
    for entry in db_cursor.execute("SELECT work FROM mytasks"):
        item_collection.append(entry[0])

if __name__ == "__main__":
    main_window = Tk()
    main_window.title("Task Organizer")
    main_window.geometry("700x420+500+200")
    main_window.resizable(False, False)
    main_window.configure(bg="#1F2833")

    connection = db.connect("taskStore.db")
    db_cursor = connection.cursor()
    db_cursor.execute("CREATE TABLE IF NOT EXISTS mytasks (work TEXT)")

    item_collection = []

    top_frame = Frame(main_window, bg="#45A29E")
    top_frame.pack(fill="both", expand=True)

    heading_label = Label(
        top_frame,
        text="TASK MANAGER\nInput your activity:",
        font=("Helvetica", 15, "bold"),
        bg="#45A29E",
        fg="#0B0C10"
    )
    heading_label.place(x=20, y=20)

    input_box = Entry(
        top_frame,
        font=("Helvetica", 14),
        width=45,
        bg="#C5C6C7",
        fg="#000000"
    )
    input_box.place(x=220, y=35)

    display_box = Listbox(
        top_frame,
        width=75,
        height=10,
        font=("Helvetica", 12),
        selectmode=SINGLE,
        bg="#EADADA",
        fg="#000000",
        selectbackground="#66FCF1",
        selectforeground="#000000"
    )
    display_box.place(x=20, y=110)

    add_btn = Button(
        top_frame,
        text="Insert",
        width=15,
        bg="#0B0C10",
        fg="white",
        font=("Helvetica", 12, "bold"),
        command=save_item
    )

    delete_btn = Button(
        top_frame,
        text="Delete Selected",
        width=15,
        bg="#0B0C10",
        fg="white",
        font=("Helvetica", 12, "bold"),
        command=remove_selected
    )

    clear_btn = Button(
        top_frame,
        text="Clear List",
        width=15,
        bg="#0B0C10",
        fg="white",
        font=("Helvetica", 12, "bold"),
        command=remove_everything
    )

    close_btn = Button(
        top_frame,
        text="Quit Application",
        width=20,
        bg="#FC4445",
        fg="white",
        font=("Helvetica", 12, "bold"),
        command=shutdown_app
    )

    add_btn.place(x=40, y=350)
    delete_btn.place(x=200, y=350)
    clear_btn.place(x=360, y=350)
    close_btn.place(x=520, y=350)

    load_data()
    refresh_display()

    main_window.mainloop()

    connection.commit()
    db_cursor.close()