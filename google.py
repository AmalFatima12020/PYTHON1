from tkinter import *
from tkinter import ttk

from deep_translator import GoogleTranslator



def change(text="type", src="english", dest="urdu"):
    return GoogleTranslator(source=src, target=dest).translate(text)



def data():
    s = comb.get().lower()  
    d = comb2.get().lower()
    masg = s1.get(1.0,END)
    textget = change(text = masg, src=s , dest=d)
    s2.delete(1.0,END)
    s2.insert(END,textget)
    

root=Tk()
root.title("TRANSLATOR")
root.geometry("500x550")
root.config(bg='Grey')

l1=Label(root,text="Tarzu",font=("Rage Italic",50,"bold"),fg="WHITE",bg="Grey")
l1.place(x=100,y=30,height=100,width=300)
f=Frame(root).pack(side=BOTTOM)
#l1=Label(root,text="->",font=("Times New Roman",20,"bold"),fg="BLACK",bg="PeachPuff")
#l1.place(x=100,y=175,height=20,width=300)

s1=Text(f,font=("Times New Roman",20,"bold"),bg="dark grey",wrap=WORD)
s1.place(x=10,y=150,height=125,width=480)

translator = GoogleTranslator(source="english", target="urdu")
list1 = translator.get_supported_languages()

comb=ttk.Combobox(f,value=list1)
comb.place(x=10, y=110, width=120, height=30)
comb.set("english")

b=Button(f,text="translate",relief=RAISED,command=data)
b.place(x=12,y=290,height=45,width=475)

comb2=ttk.Combobox(f,value=list1)
comb2.place(x=10,y=350,width=125,height=30)
comb2.set("urdu")

s2=Text(f,font=("Times New Roman",20,"bold"),bg="dark grey",wrap=WORD)
s2.place(x=10,y=390,height=125,width=480)

root.mainloop()