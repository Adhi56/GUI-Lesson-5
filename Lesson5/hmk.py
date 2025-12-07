from tkinter import *

root = Tk()
root.geometry('500x500')
root.config(background= 'white')
root.title("Converters")

def convertcurrency():
    pounds = currencyentry.get()
    if (pounds.replace('.','').isnumeric()):
        currencyerrorlabel.grid_forget()
        dollars = float(pounds) * 1.27
        currencyoutputlabel.config(text= 'Amount in Dollars = ' + str(dollars))
    else:
        currencyerrorlabel.grid(row = 1, column = 0)

def convertweight():
    kilograms = weightentry.get()
    if (kilograms.replace('.','').isnumeric()):
        weighterrorlabel.grid_forget()
        pounds = float(kilograms) * 2.20462
        weightoutputlabel.config(text= 'Weight in Pounds = ' + str(pounds))
    else:
        weighterrorlabel.grid(row = 1, column = 0)

titlelabel = Label(root, text= 'Pounds to Dollars Converter', fg= 'black', bg= 'white', bd = 20)
titlelabel.pack(side= 'top', pady = 5)

currencyframe = Frame(root)
currencyframe.pack(pady= 10)

currencylabel = Label(currencyframe, text= 'Enter the amount in Pounds: ', fg = 'black', bg = 'white')
currencylabel.grid(row = 0, column = 0)

currencyentry = Entry(currencyframe, width = 15)
currencyentry.grid(row = 0, column = 1)

currencyerrorlabel = Label(currencyframe, text= 'Please enter a valid amount..', fg = 'red')

currencyoutputlabel = Label(currencyframe, fg = 'black', bg = 'white')
currencyoutputlabel.grid(row = 2, column = 0, pady = 10)

currencybutton = Button(currencyframe, text = 'Convert', fg = 'Black', bg= 'green', bd = 20, command= convertcurrency)
currencybutton.grid(row= 3, column = 0)

weighttitlelabel = Label(root, text= 'Kilograms to Pounds Converter', fg= 'black', bg= 'white', bd = 20)
weighttitlelabel.pack(pady = 10)

weightframe = Frame(root)
weightframe.pack(pady= 10)

weightlabel = Label(weightframe, text= 'Enter the weight in Kilograms: ', fg = 'black', bg = 'white')
weightlabel.grid(row = 0, column = 0)

weightentry = Entry(weightframe, width = 15)
weightentry.grid(row = 0, column = 1)

weighterrorlabel = Label(weightframe, text= 'Please enter a valid weight..', fg = 'red')

weightoutputlabel = Label(weightframe, fg = 'black', bg = 'white')
weightoutputlabel.grid(row = 2, column = 0, pady = 10)

weightbutton = Button(weightframe, text = 'Convert', fg = 'Black', bg= 'green', bd = 20, command= convertweight)
weightbutton.grid(row= 3, column = 0)

root.mainloop()
