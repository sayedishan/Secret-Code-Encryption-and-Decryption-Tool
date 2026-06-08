from tkinter import *
from tkinter import messagebox
import base64

screen = Tk()
screen.geometry("420x420")
screen.title("Encryption and Decryption")
screen.configure(bg="black")
def encrypt():
    password=code.get()
    if password=="1234":
        screen1=Toplevel(screen)
        screen1.title("Encryption")
        screen1.geometry("400x250")
        screen1.configure(bg="black")

        message=text1.get(1.0,END)
        encode_message=message.encode("ascii")
        base64_bytes=base64.b64encode(encode_message)
        encrypt=base64_bytes.decode("ascii")

        Label(screen1,text="Your Message Is Encrypted", font="impack 13 bold",bg="black",fg="red").place(x=95,y=5)
        text2=Text(screen1, font="30",bd=4,wrap=WORD)
        text2.place(x=9,y=30,width=380,height=180)
        text2.insert(END,encrypt)

    elif(password==""):
        messagebox.showerror("ERROR","bro please enter secret key😔")
    elif(password!="1234"):
        messagebox.showerror("LOL","Bro secret key is WRONG!!!!😤")

def decrypt():
    password = code.get()
    if password == "1234":
        screen2 = Toplevel(screen)
        screen2.title("Encryption")
        screen2.geometry("400x250")
        screen2.configure(bg="black")

        message = text1.get(1.0, END)
        encode_message = message.encode("ascii")
        base64_bytes = base64.b64decode(encode_message)
        decrypt = base64_bytes.decode("ascii")

        Label(screen2, text="Your Message Is Decrypted", font="impack 13 bold", bg="black", fg="light green").place(x=95, y=5)
        text2 = Text(screen2, font="30", bd=4, wrap=WORD)
        text2.place(x=9, y=30, width=380, height=180)
        text2.insert(END, decrypt)

    elif (password == ""):
        messagebox.showerror("ERROR", "bro please enter secret key😔")
    elif (password != "1234"):
        messagebox.showerror("LOL", "Bro secret key is WRONG!!!!😤")

def reset():
    text1.delete(1.0,END)
    code.set("")

#lable
Label(screen,text="Enter the text for encryption and decryption", font="impack 14 bold underline",bg="black",fg="grey").place(x=5,y=6)
#text
text1 = Text(screen,border=4, font="20")
text1.place(x=9.5,y=45, width=400, height=120)
#label
Label(screen, text="Enter secret key", font="impack 13 bold", bg="cyan").place(x=138,y=190)
#entry visit
code=StringVar()
Entry(textvariable=code, bd=4,font="20",show="+").place(x=110,y=230)
#Encrypt button
Button(screen, text="ENCRYPT", font="arial 15 bold", bg="red",fg="white",command=encrypt).place(x=15,y=280,width=180)
#Decrypt button
Button(screen, text="DECRYPT", font="arial 15 bold", bg="green",fg="white",command=decrypt).place(x=220,y=280,width=180)
#Reset button
Button(screen, text="RESET", font="arial 15 bold", bg="grey",fg="black",command=reset).place(x=60,y=350,width=280)
mainloop()