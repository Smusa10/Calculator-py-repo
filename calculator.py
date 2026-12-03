# This import is for the GUI aspect of the calculaltor
import tkinter as tk 

# this keeps the original number inside the label
def press(key):
    equation_label.set(equation_label.get() + str(key))

def equals():
    try:  # used 'try' and 'except' blocks for error handling
        total = str(eval(equation_label.get()))
        equation_label.set(total)
    except:   
        equation_label.set("Error: press C")

def clear():
    equation_label.set("")  


root = tk.Tk()
root.geometry('450x425')
root.title("Calculator")

# Stores strings
equation_label = tk.StringVar()    

# number buttons
button1 = tk.Button(root, text="1",bg="grey",width=9, height=3, 
                    command= lambda: press("1"))
button2 = tk.Button(root, text="2",bg="grey", width=9, height=3,
                    command= lambda: press("2"))
button3 = tk.Button(root, text="3",bg="grey", width=9, height=3,
                    command= lambda: press("3"))
button4 = tk.Button(root, text="4",bg="grey", width=9, height=3,
                    command= lambda: press("4"))
button5 = tk.Button(root, text="5",bg="grey", width=9, height=3,
                    command= lambda: press("5"))
button6 = tk.Button(root, text="6",bg="grey", width=9, height=3,
                    command= lambda: press("6"))
button7 = tk.Button(root, text="7",bg="grey", width=9, height=3,
                    command= lambda: press("7"))
button8 = tk.Button(root, text="8",bg="grey", width=9, height=3,
                    command= lambda: press("8"))
button9 = tk.Button(root, text="9",bg="grey", width=9, height=3,
                    command= lambda: press("9"))
button0 = tk.Button(root, text="0",bg="grey", width=9, height=3,
                    command= lambda: press("0"))

# operator buttons
operator1 = tk.Button(root, text="/", width=13, height=5,
                      command = lambda: press("/"))
operator2 = tk.Button(root, text="*", width=13, height=5,
                      command = lambda: press("*"))
operator3 = tk.Button(root, text="-", width=13, height=5,
                      command = lambda: press("-"))
operator4 = tk.Button(root, text="+", width=13, height=5,
                      command = lambda: press("+"))

operator5 = tk.Button(root, text="=", width=9, height=3,
                      command= equals)

operator6 = tk.Button(root, text="C", width=9, height=3,
                      command=clear)

main_output = tk.Label(root,textvariable=equation_label,
                    font=('Arial', 15),
                    height=5, width=23, bg="white")


#Add the widgets in blocks, using the .pack() method
button1.pack()
button1.place(x=10, y=144)
button2.pack()
button2.place(x=110, y=144)
button3.pack()
button3.place(x=210, y=144)
button4.pack()
button4.place(x=10, y=214)
button5.pack()
button5.place(x=110, y=214)
button6.pack()
button6.place(x=210, y=214)
button7.pack()
button7.place(x=10, y=284)
button8.pack()
button8.place(x=110, y=284)
button9.pack()
button9.place(x=210, y=284)
button0.pack()
button0.place(x=110, y=354)

operator1.pack()
operator1.place(x=312 ,y=315)
operator2.pack()
operator2.place(x=312, y=215)
operator3.pack()
operator3.place(x=312, y=115)
operator4.pack()
operator4.place(x=312, y=15)
operator5.pack()
operator5.place(x=210, y=354)
operator6.pack()
operator6.place(x=10, y=354)

main_output.pack()
main_output.place(x=20, y=15)



root.mainloop()
