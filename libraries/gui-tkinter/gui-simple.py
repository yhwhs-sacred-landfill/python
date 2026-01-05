#Simple GUI
from Tkinter import *

#Create the window
root = Tk()

#Modify root window
root.title("Labeler") #Define the title 
root.geometry("200x100") #Width x Height

app = Frame(root) #Creates the frame and allows it to hold other widgets, like labels.
app.grid()

##How to create a label
#label = Label(app, text = "This is a label!")
#label.grid() #This puts the label onto our window

#First way to put text on a button
button1 = Button(app, text = "This is a button!")
button1.grid()

#Second way to put text on a button
button2 = Button(app)
button2.grid()
button2.configure(text = "This will show text")

#Third way to put text on a button
button3 = Button(app)
button3.grid()
button3["text"] = "This will show up as well"

#Kick off the event loop
root.mainloop()