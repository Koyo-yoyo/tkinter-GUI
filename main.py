from tkinter import *

window = Tk()
window.title("Penguin Draw")
window.geometry("500x300")

name_lbl = Label(window, text="Penguin Draw", fg = "white", bg = '#000000', font = ("Arial", 7), width=50)
name_lbl.grid(row=0, column=0, columnspan=4, padx=50, pady=0)

temp_lbl = Label(window, text="Penguin Draw", fg = "white", bg = '#000000', font = ("Arial", 7))
temp_lbl.grid(row=1, column=0, columnspan=2, padx=0, pady=0)

temp2_lbl = Label(window, text="Penguin Draw", fg = "white", bg = '#000000', font = ("Arial", 7))
temp2_lbl.grid(row=1, column=2, columnspan=2, padx=0, pady=0)



window.mainloop()
