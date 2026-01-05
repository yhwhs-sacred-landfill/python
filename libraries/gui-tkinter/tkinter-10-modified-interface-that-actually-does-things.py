#This is a program which combines  menubar, text area and file browser  
#into a single interface.

from Tkinter import *
from tkFileDialog import askopenfilename #Gives us a file browser function later.

class mywidgets:
    
    # __init__ is the constructor, I think.
    # Whenever we create an object of class mywidgets
    # __init__ is called. It creates an instance of mywidgets
    # and does some stuff to it. This stuff includes:
    # (1) Creating a frame.
    # (2) Calling the makeMenuBar method on the frame we just created.
    # (3) Calling the textfr method on the frame we just created.
    # (4) Packing the frame into root (I think).
    
        # I think self here refers to the new instance of the mywidget class.
	def __init__(self,root): 
		frame = Frame(root) #Create Frame in root window. Call it frame
		self.makeMenuBar(frame) #Makes "file, edit" bar.
		self.txtfr(frame) #Makes text frame
		frame.pack() #Puts both of the above in frame
		
		#We can continue this process. For example, this puts a sub-frame
		#in the frame we just made
		#subframe = Frame(frame) 
		#self.txtfr(subframe)
		#subframe.pack()
		
		return
		
	# In __init__, we used some functions that we now have to define.
	# One of these is the function txtfr, which we now define.
	
	# txtfr takes as input self (a widget instance), and a frame.
	def txtfr(self,frame): 
		# Create a frame called textfr
		textfr = Frame(frame)
		# widget attribute text defined to be Text(whatever properties)
		self.text = Text(textfr,height = 10,width = 50,background='white')
		# Create a Scrollbar in the Frame textfr created a few lines ago.
		scroll = Scrollbar(textfr)
		# Give widget's text some properties.
		self.text.configure(yscrollcommand = scroll.set)
		# Pack the widget's text into the window
		self.text.pack(side = LEFT)
		# Pack the scrollbar into the window
		scroll.pack(side = RIGHT,fill = Y)
		# Pack the textfr into the window
		textfr.pack(side = TOP)
		return
	
        # Remember, in __init__, we used some functions that we have to define.
        # We just defined one of these, called txtfr.
	# The other one was called makeMenuBar, which we now define.
	def makeMenuBar(self,frame):
	        # Many of the lines below seem to be of the form:
	        # NewName = Function(thing defined above, properties)
		menubar = Frame(frame,relief = RAISED,borderwidth = 1)
		menubar.pack()
		# Another example of a line of the form:
		# NewName = Function(thing defined above, properties)
		mb_file = Menubutton(menubar,text = 'file')
		mb_file.pack(side = LEFT)
		# Another line of the form:
		# NewName = Function(thing defined above, properties)
		mb_file.menu = Menu(mb_file)
		mb_file.menu.add_command(label = 'open',command = self.file_open)
		mb_file.menu.add_command(label = 'spawn',command = self.spawn_window)
		# Notice: We just invoked a command called self.file_open.
		# We didn't define this yet. Notice that it is defined below.
		
		# EDIT MENU
		mb_edit = Menubutton(menubar,text = 'edit')
		mb_edit.pack(side = LEFT)
		mb_edit.menu = Menu(mb_edit)
		mb_edit.menu.add_command(label = 'copy')
		
		# HELP MENU
		mb_help = Menubutton(menubar,text = 'help')
		mb_help.pack(padx = 25,side = RIGHT)
		mb_help.menu = Menu(mb_help)
		
		# THIS DOES SOMETHING
		mb_file['menu'] = mb_file.menu
 		mb_edit['menu'] = mb_edit.menu
 		mb_help['menu'] = mb_help.menu
		return
		
		
	# The command "file_open" we used above has not yet been defined.
	# That's what we do here. We want it to open a file when we click on the
	# Menubutton under "File", just like in most programs.
	def file_open(self):
		#root = Tk() #I think I fixed a bug by removing this!
		filename = askopenfilename(filetypes=[("allfiles","*"),("pythonfiles","*.py")])
		print filename

	def spawn_window(self):
		window = Tk()
		frame = Frame(window) #Create Frame in root window. Call it frame
		self.makeMenuBar(frame) #Makes "file, edit" bar.
		self.txtfr(frame) #Makes text frame
		frame.pack() #Puts both of the above in frame
		window.title('My spawned window') #Change title.

# Define the main function of the program. 
# This will call all the stuff defined above.
def main():
	root = Tk()                  #Create a new Tk() window. Call it root.
	mywidgets(root)              #Create an instance of the class mywidgets.
	root.title('My interface')   #Give the root window a title.
	root.mainloop()              #Call the all-important loop that makes the GUI.

# Having defined everything we defined above, 
# the "body" of the program is only one line.
# That means we did a pretty good job of nesting
# modules inside of modules to make life easy for us.
main()