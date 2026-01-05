#!/usr/bin/env python
import Tkinter as tk
import tkFont

# Note: When you create a widget, it does not appear until you register it with a geometry manager. 
# Hence, construction and placing of a widget is a two-step process that goes something like this:
# self.thing = tk.Constructor(parent, ...)
#    self.thing.grid(...)

class Application(tk.Frame):
	def __init__(self, master=None):
		tk.Frame.__init__(self, master)
		self.grid()
		
		self.funfont = tkFont.Font(family='Helvetica',
			size=16, weight='bold', slant='italic')

		#Make buttons by calling the button functions below.
		self.makeQuitButton()
		self.makeFunButton()
		self.makeClrClipButton()

		#Make textbox & checkbox by calling the two functions below.
		self.makeEntryWidget()
		self.makeCheckBox()
		self.makeOptionMenu()

		##Optional stuff to configure the grid.
		#self.columnconfigure(0,minsize=200)
		#self.rowconfigure(1,minsize=200)
		#self.columnconfigure(0, weight=3)


	def makeQuitButton(self,button_text='Quit'):
		self.btxt = button_text
		self.quitButton = tk.Button(self, text=self.btxt,
			command=self.quit)
		self.quitButton.grid()

	def makeFunButton(self,button_text='Fun!'):
		self.btxt = button_text
		self.funButton = tk.Button(self,text=self.btxt,
			command=self.quitButton.flash,font=self.funfont)
		self.funButton.grid(column=2,rowspan=3)

	def makeClrClipButton(self,button_text='Clear Clipboard'):
		self.btxt = button_text
		self.clearButton = tk.Button(self, text=self.btxt,
			command=self.clipboard_clear)
		self.clearButton.grid()

	def makeEntryWidget(self):
		self.entryWidget = tk.Entry(self)
		self.entryWidget.grid()	

	def makeCheckBox(self):
		self.checkBox = tk.Checkbutton(self)
		self.checkBox.grid()

	def makeOptionMenu(self):
		optionList = ('train', 'plane', 'boat')
		self.v = tk.StringVar()
		self.v.set(optionList[0])
		self.optionMenu = tk.OptionMenu(self, self.v, *optionList)
		self.optionMenu.grid()

app = Application()
app.master.title('Jason\'s application')
app.mainloop()  
