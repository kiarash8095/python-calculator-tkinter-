from tkinter import *

class Calculator:
    
    def __init__(self,master):
        self.master = master
        master.title = 'Python Calculator'
        self.equation = Entry(self.master, width=35, borderwidth=5)
        self.equation.grid(row=0, column=0, columnspan=4, padx=5, pady=5)
        
        self.addBtn()
        
    def addBtn(self):
        b0 = self.createBtn(0)
        b1 = self.createBtn(1)
        b2 = self.createBtn(2)
        b3 = self.createBtn(3)
        b4 = self.createBtn(4)
        b5 = self.createBtn(5)
        b6 = self.createBtn(6)
        b7 = self.createBtn(7)
        b8 = self.createBtn(8)
        b9 = self.createBtn(9)
        b_add = self.createBtn('+')
        b_min = self.createBtn('-')
        b_mult = self.createBtn('*')
        b_div = self.createBtn('/')
        b_clear = self.createBtn('c')
        b_equal = self.createBtn('=')
        
        row1 = [b7,b8,b9, b_add]
        row2 = [b4,b5,b6, b_min]
        row3 = [b1,b2,b3, b_mult]
        row4 = [b_clear,b0,b_div, b_equal]
        
        r = 1
        for row in [row1,row2,row3,row4]:
            c = 0
            for btn in row:
                btn.grid(row=r, column=c, columnspan=1)
                c+=1
            r+=1
            
    def createBtn(self, value):
        return Button(self.master, text=value, width=10,height=5, command=lambda: self.clickBtn(str(value)))
    
    def clickBtn(self, value):
        current_input = str(self.equation.get())
        
        if value == 'c':
            self.equation.delete(-1, END)
        elif value == '=':
            answer = str(eval(current_input))
            self.equation.delete(0, END)
            self.equation.insert(0, answer)
        else:
            self.equation.delete(0, END)
            self.equation.insert(0, current_input+value)
        
root = Tk()
gui = Calculator(root)

root.mainloop()