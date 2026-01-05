#This is program that creates a menubar using Tkinter widgets.
#A menubar is just a frame that holds menus.
#We will then pass menubar to all of the subsequent menus we'll define
#(File, Edit, Help, etc.) as the parent function.

#A menu in Tk is a combination of a Menubutton (the title of the menu) and
#the Menu (what drops down when the Menubutton is pressed)

from Tkinter import *

class mywidgets:
	def __init__(self,root):
		frame = Frame(root)
		self.makeMenuBar(frame)
		frame.pack()
		return


	def makeMenuBar(self,frame):
		menubar = Frame(frame,relief=RAISED,borderwidth=1)
		menubar.pack()
		
	#A menu in Tk is a combination of a Menubutton (the title of the menu)
        #and the Menu (what drops down when the Menubutton is pressed)

       		#Recall: menubar was the name we gave the frame created above.
       		#Now, when we type Menubutton(menubar,text='file'), we're
       		#telling Tkinter to add a Menubutton to that menubar frame.
       		
       		#Here we create:
		#(1) the file Menubutton, 
		#(2) its menu, and 
		#(3) that menu's commands
       		
		#So first, we assign the name mb_file to a new Menubutton
		mb_file = Menubutton(menubar,text='file')
		#We say where to pack it.
		mb_file.pack(side=LEFT)
		#And we give our menubutton named mb_file a Menu (dropdown list)
		#which we will call mb_file.menu, to make things easy.
		mb_file.menu = Menu(mb_file)
	        #Once we've specified the menubutton (i.e., mb_file) and the 
	        #menu (i.e., mb_file.menu), we can add different commands to
	        #the menu (the dropdown list) we just created.
		mb_file.menu.add_command(label = 'open')
		mb_file.menu.add_command(label = 'close')
		
	#That was the file menu. Now let's create Edit and Help in the same way.
		
		#Here we create the edit Menubutton, its menu, and commands
		mb_edit = Menubutton(menubar,text='edit')
		mb_edit.pack(side=LEFT)
		mb_edit.menu = Menu(mb_edit)
		mb_edit.menu.add_command(label='copy')
		mb_edit.menu.add_command(label='paste')
		
		#Here we create the help Menubutton, but no menu or commands
		mb_help = Menubutton(menubar,text='help')
		mb_help.pack(padx=25,side=RIGHT)
		
		#Not sure what this is, but it seems to be binding the drop down
		#menus that we just made (i.e., the mb_stuff.menu things) to some
		#variable the program needs a value for.
		mb_file['menu'] = mb_file.menu
		mb_edit['menu'] = mb_edit.menu
		return 

def main():
	root = Tk()
	k=mywidgets(root)
	root.title('Menu bar')
	root.mainloop()
main()