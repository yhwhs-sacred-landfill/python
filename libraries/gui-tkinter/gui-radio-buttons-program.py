from Tkinter import *

class Application(Frame):
    """ A GUI application with check buttons """
    
    def __init__(self, master):
        """ Initialize the frame """
        Frame.__init__(self, master)
        self.grid()
        self.create_widgets()
        
    def create_widgets(self):
        """ Create widgets for movie type choice """
        Label(self,
              text = "Choose your favorite type of movie."
              ).grid(row = 0, column = 0, sticky = W)
        
        #Instructions
        Label(self, 
              text = "Select one: "
              ).grid(row = 1, column = 0, sticky = W)
        
        #Variable for single faorite type of movie
        self.favorite = StringVar()
        self.favorite.set("1") #Makes the buttons unchecked by default

        Radiobutton(self, 
                    text="Comedy", 
                    variable = self.favorite, 
                    value = "comedy.\n"
                            "That's funny.",
                    command = self.update_text
                    ).grid(row = 2, column = 0, sticky = W)

        Radiobutton(self, 
                    text="Drama", 
                    variable = self.favorite, 
                    value = "drama.\n"
                            "That's boring.",
                    command = self.update_text
                    ).grid(row = 3, column = 0, sticky = W)

        Radiobutton(self, 
                    text="Romance", 
                    variable = self.favorite, 
                    value = "romance.\n"
                            "That's gay.",
                    command = self.update_text
                    ).grid(row = 4, column = 0, sticky = W)  
        
        self.result = Text(self, width = 40, height = 5, wrap = WORD)
        self.result.grid(row = 5, column = 0, columnspan = 3)
        
    def update_text(self):
        """ Update text widget and display favorite movie type """
        message = "Your favorite type of movie is "
        message += self.favorite.get()
        
        self.result.delete(0.0, END)
        self.result.insert(0.0, message)
        
root = Tk()
root.title("Movie Chooser")
app = Application(root)

root.mainloop()