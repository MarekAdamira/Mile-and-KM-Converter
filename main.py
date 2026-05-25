import tkinter

window = tkinter.Tk()
window.title("Mile to Km Converter")
window.minsize(300, 200)
window.config(padx=20, pady=20)


def button_clicked():
    number = float(input.get())
    if radio_state.get() == 1:
        result = number * 1.60934
        result_label.config(text=result)
    elif radio_state.get() == 2:
        result = number * 0.621371
        result_label.config(text=result)


#text label2
text_label2 = tkinter.Label(text="Type a number and choose to what you want to convert")
text_label2.grid(column=0, row=1)


#text label
text_label = tkinter.Label(text="is equal to:")
text_label.grid(column=0, row=2)

#result label
result_label = tkinter.Label(text=0)
result_label.grid(column=2, row=2)

#button
button = tkinter.Button(text="Calculate", command=button_clicked)
button.grid(column=2, row=4)

#Entry
input = tkinter.Entry(width=10)
input.grid(column=2, row=1)


radio_state = tkinter.IntVar()
radiobutton1 = tkinter.Radiobutton(text="Miles", value=1, variable=radio_state)
radiobutton2 = tkinter.Radiobutton(text="Km", value=2, variable=radio_state)
radiobutton1.grid(column=6, row=1)
radiobutton2.grid(column=6, row=2)

window.mainloop()
