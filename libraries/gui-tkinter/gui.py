import Tkinter #Tkinter in Python 2, tkinter in Python 3.
import turtle  #This module is for graphics, somehow.
import sys     #Imports the sys module.
import os      #Imports the os module.

def main():

    #Creates a window using the Tk() function, & names it root.
    root = Tkinter.Tk()

    #Now create a "widget." These are parts of windows in GUIs.
    #Tkinter = name of module.
    #Canvas is the Canvas constructor.
    #Any time we create a widget, we say where it ends up. Here, it's root.
    cv = Tkinter.Canvas(root, width = 600, height = 600)

    #Now we need to put the widget in the root window. Lots of ways to do this.
    #One of these ways is called "packing."
    #LEFT is a constant in the Tkinter module that says where to place a widget.
    cv.pack(side = Tkinter.LEFT)

    #Now let's change the title of the root window.
    #At this point, the window's title is tk (Tkinter's default window name)
    #We'll change it by sending a mutator method to the root window.
    root.title("Jason's window")

    #The turtle module is for graphics, somehow.
    #Turtle normally creates its own canvas, but we'll use RawTurtle
    #because we want to use the canvas we just created.
    #cv specifies which canvas we're using.
    t = turtle.RawTurtle(cv)

    #This gets the screen object.
    screen = t.getscreen()

    #This is not necessary, I think. If we don't include this, there's a tiny
    #arrow in our window pointing to the right. I don't know why.
    screen.setworldcoordinates(0,0,600,600)

    #We want to be able to draw things within this. Let's create some buttons.
    #To do this, we create another widget called a frame.
    frame = Tkinter.Frame(root) #Frame function called. Put in root window.
    frame.pack(side = Tkinter.RIGHT, fill = Tkinter.BOTH) #How to put it in root
    screen.tracer(0) #This was added later, to keep dragHandler from crashing.

    #Create a quit button.
    #The button will call an "event handler."
    #An event handler is a function that takes care of whatever needs to be done
    #when we click a button in a GUI. Normally, defining functions within functions
    #is not a great idea, but in this case, it makes sense.

    def quitHandler():
        print "Goodbye"
        #Video's author said to use sys.exit(0) here, but that doesn't work.
        #Instead, we have to use:
        os._exit(1)

    quitButton = Tkinter.Button(frame, text = "Quit", command = quitHandler)
    quitButton.pack()

    #Create a text entry object.
    textLab = Tkinter.Label(frame, text = "Text to write") #Make a label for textbox
    textLab.pack() #Pack the label into the frame.

    textVar = Tkinter.StringVar() #Create a string variable
    textVar.set("Hello World")    #Set it to "Hello World", and put it in...

    textEntry = Tkinter.Entry(frame, textvariable = textVar) #A box for text.
    textEntry.pack() #Pack the text into the frame

    def writeHandler():
        t.write(textVar.get())

    writeButton = Tkinter.Button(frame, text = "Write Text", command = writeHandler)
    writeButton.pack()


    #One of the turtle screen methods is "onclick."
    #It responds to clicks on the canvas.
    #We'll define a click handler, and activate it in response to a click.
    def clickHandler(x,y):
        t.goto(x,y)
        screen.update() #Added this to keep dragHandler from crashing.

    #Call the clickHandler we just defined when we click on the screen.
    screen.onclick(clickHandler)

    #Another thing you can do with a turtle is drag it around.
    def dragHandler(x,y):
        t.goto(x,y)
        screen.update() #Added this to keep dragHandler from crashing.

    #Call the clickHandler we just defined when we click on the screen.
    t.ondrag(dragHandler)

    #At this point, we can drag the turtle around the screen to draw.
    #But if we drag too fast, the stack overflows and Python crashes, because
    #the dragHandler() function is being called too frequently.

    #GUI programming is event driven. mainloop listens for events.
    Tkinter.mainloop()

if __name__ == "__main__":
    main()
