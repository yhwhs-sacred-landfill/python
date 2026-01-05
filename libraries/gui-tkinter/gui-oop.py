#Demonstrates how to use a class with Tkinter
from Tkinter import *

class Application(Frame):
    """ A GUI application with three buttons """
    
    def __init__(self, master):
        """ Initialize the frame """
        Frame.__init__(self, master)
        self.grid()
        self.create_widgets()
    
    def create_widgets(self):
        """ Create three buttons that do nothing """
        #Create first button
        self.button1 = Button(self, text = "This is the first button")
        self.button1.grid()
        
        #Create second button
        self.button2 = Button(self)
        self.button2.grid()
        self.button2.configure( text = "This will show up text" )
        
        #Create third button
        self.button3 = Button(self)
        self.button3.grid()
        self.button3["text"] = "This will also show text"
        
root = Tk()
root.title("Lazy buttons")
root.geometry("200x85")

app = Application(root)
root.mainloop()