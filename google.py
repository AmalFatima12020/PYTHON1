from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

root = Tk()
root.title("TRANSLATOR")
root.geometry("500x550")
root.config(bg='Grey')

f = Frame(root, bg='Grey')
f.pack(fill=BOTH, expand=True)

l1 = Label(f, text="Tarzu", font=("Arial", 50, "bold"), fg="WHITE", bg="Grey")
l1.place(x=100, y=10, height=100, width=300)

s1 = Text(f, font=("Times New Roman", 20, "bold"), bg="dark grey", wrap=WORD)
s1.place(x=10, y=125, height=125, width=480)

translator = GoogleTranslator(source="english", target="urdu")
list1 = translator.get_supported_languages()

comb = ttk.Combobox(f, values=list1)
comb.place(x=10, y=90.75, width=120, height=30)
comb.set("english")

comb2 = ttk.Combobox(f, values=list1)
comb2.place(x=10, y=350, width=125, height=30)
comb2.set("urdu")

s2 = Text(f, font=("Times New Roman", 20, "bold"), bg="dark grey", wrap=WORD)
s2.place(x=10, y=390, height=125, width=480)

# Function definitions AFTER UI elements are created
def change(text="type", src="english", dest="urdu"):
    return GoogleTranslator(source=src, target=dest).translate(text)

def swaplang():
    lang1 = comb.get()
    lang2 = comb2.get()
    comb.set(lang2)
    comb2.set(lang1)

def data():
    try:
        s = comb.get().lower()
        d = comb2.get().lower()
        masg = s1.get(1.0, END).strip()
        if masg:
            textget = change(text=masg, src=s, dest=d)
            s2.delete(1.0, END)
            s2.insert(END, textget)
    except Exception as e:
        s2.delete(1.0, END)
        s2.insert(END, f"Error: {str(e)}")

# Buttons created AFTER functions
swap = Button(f, text="Swap Languages", relief=RAISED, command=swaplang)
swap.place(x=12, y=260, height=40, width=475)

b = Button(f, text="translate", relief=RAISED, command=data)
b.place(x=12, y=305, height=40, width=475)

root.mainloop()