from tkinter import *

root = Tk()
root.geometry('500x700')
root.config(background= 'light blue')
root.title('Weight Converter')

def gramstopounds():
    grams = gramsentry.get()
    if (grams.replace('.','').isnumeric()):
        errorlabel1.grid_forget()
        pounds = float(grams)/453.59237
        outputlabel1.config(text='Pounds: '+ str(pounds))
    else:
        errorlabel1.grid(row = 1,column = 0) 

titlelabel = Label(text = 'Grams -> Pounds', fg = 'black', bg= 'light blue', bd = 20)
titlelabel.pack(side='top',pady=5)

frame1 = Frame(root)
frame1.pack(pady=15)

gramslabel = Label(frame1, text= 'Enter weight in grams: ', fg = 'black', bg='light blue', bd= 15)
gramslabel.grid(row=0,column=0)

gramsentry = Entry(frame1, width= 15)
gramsentry.grid(row=1,column=0)

errorlabel1 = Label(frame1, text = 'Please enter a valid weight...', fg = 'red', bg = 'light blue')
outputlabel1 = Label(frame1, fg = 'black', bg = 'light blue')
outputlabel1.grid(row=2,column=0,pady=15)

convertbutton1 = Button(frame1, text= 'Convert', bg= 'Green', fg = 'Black', bd = 20,command= gramstopounds)
convertbutton1.grid(row = 3,column = 0)

frame2 = Frame(root)
frame2.pack(pady=15)

poundslabel = Label(frame2, text = 'Enter weight in pounds: ',fg = 'black', bg = 'light blue', bd = 15)
poundslabel.grid(row = 0,column =0)

poundsentry =Entry(frame2, width =15)
poundsentry.grid(row=1,column = 0)

errorlabel2 = Label(frame2, text = 'Please enter a valid weight...', fg = 'red', bg = 'light blue')

root.mainloop()
