# This program creates a text area which contains room for multiple lines of text 

from Tkinter import *

class mywidgets:
	def __init__(self,root):
		frame = Frame(root) #frame_name_we_choose = Frame(window_name_we_choose)
		frame.pack()        #Pack frame into a window.
		self.txtfr(frame)
		return

	def txtfr(self,frame):
		
		#Define a new frame and put a text area in it
		textfr=Frame(frame)
		self.text=Text(textfr,height=10,width=50,background='white')
		
		#Put a scroll bar in the frame
		scroll=Scrollbar(textfr)
		self.text.configure(yscrollcommand=scroll.set)
		
		#Pack everything
		self.text.pack(side=LEFT) #Here we pack the text
		scroll.pack(side=RIGHT,fill=Y) #Here we pack the scrollbar
		textfr.pack(side=TOP) #Here we pack the textframe
		return
def main():
	root = Tk()
	s = mywidgets(root)
	root.title('textarea')
	root.mainloop()
main()