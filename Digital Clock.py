import tkinter as tk
import datetime
def showtime():
    x=datetime.datetime.now()
    t=x.strftime("%H : %M : %S")
    label2.config(text=t,font=("Times new roman",20))
    label2.after(1000,showtime)
screen=tk.Tk()
screen.title("Digital Clock")
screen.geometry("300x300")
screen.configure(bg="#ff8d87")
label1=tk.Label(text="Digital Clock",background="black",foreground="white",width=25,height=2)
label1.place(x=20,y=20)
button1=tk.Button(text="Show Time",background="blue",foreground="blue",width=20,height=2,command=showtime)
button1.place(x=20,y=60)
label2=tk.Label(text="")
label2.place(x=30,y=150)
