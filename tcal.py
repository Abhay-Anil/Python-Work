from tkinter import *

root = Tk()
root.title("Calculator")
root.geometry("420x600")
root.config(bg="lightyellow")
root.resizable(False, False)
a=StringVar()

def calc(num):
    global current
    current=a.get()
    num_str=str(num)

    if num_str in ["+", "-", "*", "/", "//","%"]:
        if current and current[-1] in ["+", "-", "*", "/", "//","%"]:
            a.set(current[:-1]+num_str)
        else:
            a.set(current+num_str)
    else:
        if num_str.isdigit() and (current=='0' or current =="" or current == "Error"):
            a.set(num_str)
        else:
            a.set(current+num_str)

def eql():
    try:
        expression = a.get()
        result = str(eval(expression))
        a.set(result)
    except:
        a.set("Error")

def clear():
    a.set("")

def backspace():
    current=a.get()
    a.set(current[:-1])


entry = Entry(root, font=("Arial", 24), relief="raised", justify="right", width=22,textvariable=a)
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=10, ipady=10)

btn7 = Button(root, text="7", font=("Arial", 20), width=5, height=2,command=lambda:calc(7))
btn7.grid(row=1, column=0, padx=5, pady=5)

btn8 = Button(root, text="8", font=("Arial", 20), width=5, height=2,command=lambda:calc(8))
btn8.grid(row=1, column=1, padx=5, pady=5)

btn9 = Button(root, text="9", font=("Arial", 20), width=5, height=2,command=lambda:calc(9))
btn9.grid(row=1, column=2, padx=5, pady=5)

btn_div = Button(root, text="/", font=("Arial", 20), width=5, height=2,command=lambda:calc('/'))
btn_div.grid(row=1, column=3, padx=5, pady=5)

btn4 = Button(root, text="4", font=("Arial", 20), width=5, height=2,command=lambda:calc(4))
btn4.grid(row=2, column=0, padx=5, pady=5)

btn5 = Button(root, text="5", font=("Arial", 20), width=5, height=2,command=lambda:calc(5))
btn5.grid(row=2, column=1, padx=5, pady=5)

btn6 = Button(root, text="6", font=("Arial", 20), width=5, height=2,command=lambda:calc(6))
btn6.grid(row=2, column=2, padx=5, pady=5)

btn_mul = Button(root, text="*", font=("Arial", 20), width=5, height=2,command=lambda:calc('*'))
btn_mul.grid(row=2, column=3, padx=5, pady=5)

btn1 = Button(root, text="1", font=("Arial", 20), width=5, height=2,command=lambda:calc(1))
btn1.grid(row=3, column=0, padx=5, pady=5)

btn2 = Button(root, text="2", font=("Arial", 20), width=5, height=2,command=lambda:calc(2))
btn2.grid(row=3, column=1, padx=5, pady=5)

btn3 = Button(root, text="3", font=("Arial", 20), width=5, height=2,command=lambda:calc(3))
btn3.grid(row=3, column=2, padx=5, pady=5)

btn_sub = Button(root, text="-", font=("Arial", 20), width=5, height=2,command=lambda:calc('-'))
btn_sub.grid(row=3, column=3, padx=5, pady=5)

btn_percent = Button(root, text="%", font=("Arial", 20), width=5, height=2,command=lambda:calc('%'))
btn_percent.grid(row=4, column=0, padx=5, pady=5)

btn0 = Button(root, text="0", font=("Arial", 20), width=5, height=2,command=lambda:calc(0))
btn0.grid(row=4, column=1, padx=5, pady=5)

btn_floordiv = Button(root, text="//", font=("Arial", 20), width=5, height=2,command=lambda:calc('//'))
btn_floordiv.grid(row=4, column=2, padx=5, pady=5)

btn_add = Button(root, text="+", font=("Arial", 20), width=5, height=2,command=lambda:calc('+'))
btn_add.grid(row=4, column=3, padx=5, pady=5)

btn_clear = Button(root, text="C", font=("Arial", 20), width=5, height=2,command=lambda:clear())
btn_clear.grid(row=5, column=0, padx=5, pady=5)

btn_equal = Button(root, text="=", font=("Arial", 20), bg="light blue", width=12, height=2,command=lambda:eql())
btn_equal.grid(row=5, column=1,columnspan=2, padx=5, pady=5)

btn_backspace = Button(root, text="⬅️", font=("Arial", 20), width=5, height=2,command=lambda:backspace())
btn_backspace.grid(row=5, column=3, padx=5, pady=5)

root.mainloop()
