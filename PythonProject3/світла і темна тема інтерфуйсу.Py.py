from customtkinter import *

window = CTk()
window.title('Вікно')
window.geometry("500x500")

text = CTkLabel(window, text='Hello Logika!')
text.pack()

btn = CTkButton(window, text='Світла сторона' )
btn.pack()

window.configure(fg_color="lightblue")

btn = CTkButton(window, text='Темна сторона' )
btn.pack()

window.configure(fg_color="lightblue")

window.configure(fg_color="yellow")

window.mainloop()