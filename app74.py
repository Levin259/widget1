from tkinter import *
from PIL import Image, ImageTk

root=Tk()
root.geometry('400x400')
root.title('image')

upload=Image.open('OIP (7).png')
image=ImageTk.PhotoImage(upload)

label=Label(root, image=image, width=300, height=350)
label.place(x=50, y=0)
label2=Label(root, text="This is how you put an image in tkinter")
label2.place(x=40, y=360)
root.mainloop()