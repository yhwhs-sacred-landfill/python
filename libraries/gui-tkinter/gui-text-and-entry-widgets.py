from Tkinter import *

class Application(Frame):
    """ A GUI application with three buttons """
    
    def __init__(self, master):
        """ Initialize the frame """
        Frame.__init__(self, master)
        self.grid()
        self.create_widgets()
    
    def create_widgets(self):
        """ Create button text and entry widgets """
        self.instruction = Label(self, text = "Enter the password")
        self.instruction.grid(row = 0, column = 0, columnspan = 2, sticky = W)
        
        self.password = Entry(self)
        self.password.grid(row = 1, column = 1, sticky = W)
        
        self.submit_button = Button(self, text = "Submit", command = self.reveal)
        self.submit_button.grid(row = 2, column = 0, sticky = W)
        
        self.text = Text(self, width = 35, height = 5, wrap = WORD) #wrap can be WORD, CHAR, or NONE
        self.text.grid(row = 3, column = 0, columnspan = 2, sticky = W)
        
    def reveal(self):
        """ Display message based on the password typed in """
        content = self.password.get()
        
        if content == "password":
            message = "You win!"
        else:
            message = "Access denied, motherfucker."
        
        self.text.delete(0.0, END)
        self.text.insert(0.0, message) ##0.0 is the position to insert the text
        
root = Tk()
root.title("Password")
root.geometry("250x150")
app = Application(root)

root.mainloop()