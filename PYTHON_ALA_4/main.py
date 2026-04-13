from tkinter import *
import database

def add_task():
    database.insert(title_text.get(), subject_text.get(), date_text.get(), status_text.get())
    list_tasks()

def list_tasks():
    task_list.delete(0, END)
    for row in database.view():
        task_list.insert(END, row)

def delete_task():
    selected = task_list.get(task_list.curselection())
    database.delete(selected[0])
    list_tasks()

def update_task():
    selected = task_list.get(task_list.curselection())
    database.update(selected[0], title_text.get(), subject_text.get(), date_text.get(), status_text.get())
    list_tasks()

def get_selected(event):
    global selected_tuple
    index = task_list.curselection()[0]
    selected_tuple = task_list.get(index)

    e1.delete(0, END)
    e1.insert(END, selected_tuple[1])

    e2.delete(0, END)
    e2.insert(END, selected_tuple[2])

    e3.delete(0, END)
    e3.insert(END, selected_tuple[3])

    e4.delete(0, END)
    e4.insert(END, selected_tuple[4])


window = Tk()
window.title("Student Study Planner")

# Labels
Label(window, text="Task").grid(row=0, column=0)
Label(window, text="Subject").grid(row=0, column=2)
Label(window, text="Date").grid(row=1, column=0)
Label(window, text="Status").grid(row=1, column=2)

# Entries
title_text = StringVar()
e1 = Entry(window, textvariable=title_text)
e1.grid(row=0, column=1)

subject_text = StringVar()
e2 = Entry(window, textvariable=subject_text)
e2.grid(row=0, column=3)

date_text = StringVar()
e3 = Entry(window, textvariable=date_text)
e3.grid(row=1, column=1)

status_text = StringVar()
e4 = Entry(window, textvariable=status_text)
e4.grid(row=1, column=3)

# Listbox
task_list = Listbox(window, height=10, width=50)
task_list.grid(row=2, column=0, rowspan=6, columnspan=2)

task_list.bind('<<ListboxSelect>>', get_selected)

# Buttons
Button(window, text="Add Task", width=12, command=add_task).grid(row=2, column=3)
Button(window, text="View Tasks", width=12, command=list_tasks).grid(row=3, column=3)
Button(window, text="Update", width=12, command=update_task).grid(row=4, column=3)
Button(window, text="Delete", width=12, command=delete_task).grid(row=5, column=3)
Button(window, text="Close", width=12, command=window.destroy).grid(row=6, column=3)

window.mainloop()