from tkinter import *

root = Tk()
root.geometry('500x400')
root.config(background= 'white')
root.title("Celsius to Fahrenheit Converter")

def convert():
    celsius = tempentry.get()
    if (celsius.replace('.','').isnumeric()):
        errorlabel.grid_forget()    
        fahrenheit = (float(celsius)*9/5) +32
        outputlabel.config(text= 'Temperature in Fahrenheit = '+ str(fahrenheit))

    else:
        errorlabel.grid(row = 1,column=0)

titlelabel = Label(root, text= 'Celsius -> Fahrenheit', fg= 'black', bg= 'white', bd = 20)
titlelabel.pack(side= 'top', pady = 5)

frame = Frame(root)
frame.pack(pady= 15)

templabel = Label(frame, text= 'Enter the temperature in Celsius: ',fg = 'black', bg= 'white')
templabel.grid(row = 0, column= 0)

tempentry = Entry(frame, width = 15)
tempentry.grid(row=0, column=1)

errorlabel = Label(frame, text= 'Please enter a valid temperature..', fg = 'red')
outputlabel = Label(frame, fg= 'white')
outputlabel.grid(row=2,column=0, pady = 10)

convertbutton = Button(frame, text = 'Convert', fg = 'Black', bg= 'green', bd = 20, command= convert)
convertbutton.grid(row= 3, column = 0)

root.mainloop()
