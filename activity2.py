#Write a Python program to create a Denominator Calculator to calculate the number of notes of denominations - 2000, 500, and 100 for the amount entered by the user. and create its GUI for the user by using the Tkinter library.
from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("Denomination calculator")
root.configure(bg="light blue")
root.geometry("650x400")
upload=Image.open("calculator.png")
upload=upload.resize((100,100))
Image=ImageTk.PhotoImage(upload)
label1=Label(root,image=Image)
label1.pack()
def calculate():
    amount=int(entry.get())
    if amount%100!=0:
        messagebox.showerror("Error","Please enter a valid amount")
    else:
        notes_2000=amount//2000
        amount=amount%2000
        notes_500=amount//500
        amount=amount%500
        notes_100=amount//100
        result="Number of notes:\n2000: {}\n500: {}\n100: {}".format(notes_2000,notes_500,notes_100)
        messagebox.showinfo("Result",result)
label2=Label(root,text="Enter the amount:",bg="light blue",font=("Arial",14))
label2.pack()
entry=Entry(root,font=("Arial",14))
entry.pack()
button=Button(root,text="Calculate",command=calculate,font=("Arial",14))
button.pack()
root.mainloop()
