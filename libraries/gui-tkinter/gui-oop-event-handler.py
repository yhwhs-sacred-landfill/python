#Demonstrates how to use a class with Tkinter
from Tkinter import *

class Application(Frame):
    """ A GUI application with three buttons """
    
    def __init__(self, master):
        """ Initialize the frame """
        Frame.__init__(self, master)
        self.grid()
        self.button_clicks = 0 #Count the number of button clicks
        self.create_widgets()
    
    def create_widgets(self):
        """ Create button which displays the number of clicks """
        self.button = Button(self)
        self.button["text"] = "Total Clicks: 0"
        self.button["command"] = self.update_count
        self.button.grid()
        
    #Create the event handler (Method to update count)
    def update_count(self):
        """ Increase the click count and display the new total """
        self.button_clicks += 1
        self.button["text"] = "Total Clicks: " + str(self.button_clicks)
        
root = Tk()
root.title("Clicky buttons")
root.geometry("250x85")

app = Application(root)
root.mainloop()