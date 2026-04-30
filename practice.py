import tkinter as tk  

win = tk.Tk()
win.geometry("640x440")
win.title("This is my app ")
win.config(bg="lightblue")
win.minsize(200,100)


tk.Label(win, text="Enter your name :", bg="lightblue", font=("arial",12)).grid(row=0, column=0, padx=10, pady=10)

e = tk.Entry(win, width=50)
e.grid(row=0, column=1)

tk.Label(win, text="Enter Your Country name :", bg="lightblue",font=("arial",12)).grid(row=1,column=0,padx=10, pady=10)

e1 = tk.Entry(win, width=50)
e1.grid(row=1, column=1)

tk.Label(win, text="enter your age :",bg="lightblue",font=("arial",12)).grid(row=2,column=0,padx=10,pady=10)

e2 = tk.Entry(win,width=50)
e2.grid(row=2,column=1)

gender_var = tk.StringVar()

tk.Label(win, text="Gender : ",bg="lightblue",font=("arial", 12)).grid(row=3, column=0)

tk.Radiobutton(win, text="Male", variable=gender_var, value="Male", bg="lightblue").grid(row=3, column=1)
tk.Radiobutton(win, text="Female", variable=gender_var, value="Female", bg="lightblue").grid(row=3, column=2)

def show():
    name = e.get()
    country = e1.get()
    age = e2.get()
    gender = gender_var.get()

    print(name , country, age, gender)

btn = tk.Button(win, text="submit", command= show, bg="lightgreen", font="arial", )
btn.grid(row=6, column=0, columnspan=4, padx=50, pady=50)

win.mainloop()
 