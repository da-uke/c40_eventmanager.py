from tkinter import *
from tkinter import messagebox
from datetime import date
import random
root=Tk()
root.title("Dodgey application")
root.geometry("1000x600")
wabubs=[
    "Microwave"
    ,"Fridge"
    ,"Toaster"
    ,"Bed"
    ,"Bag"
]
def clikclak(event):
    print(event.keysym)
root.bind("<Key>",clikclak)
def clakclik(event):
    print("Clickety Clackety goes the button")
btn=Button(text="Clickety Clackety")
btn.pack()
root.bind("<Button-1>",clakclik)
def scan():
    messagebox.showwarning("Wabub Alert", "There is a Wabub in your "+random.choice(wabubs))
btn2=Button(text="Wabub scan",command=scan)
btn2.pack()


root.mainloop()