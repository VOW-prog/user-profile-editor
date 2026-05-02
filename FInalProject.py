
import tkinter as tk
from tkinter import messagebox
import os


root = tk.Tk()
root.geometry = ("1000x1400")
# text_var = tk.StringVar()


# BACK
def create(): 
    file_name = name_entry.get() + ".txt"
    teksfile = name_entry2.get("1.0",tk.END)

    with open(file_name, "w") as file:
        file.write(teksfile)
    with open(file_name, "r") as f:
        v = f.read()

        name_entry2.delete("1.0", tk.END)
        name_entry3.delete("1.0", tk.END)
        name_entry3.insert(tk.END, v)
       
    messagebox.showinfo("INFO","Data Berhasil Diinput")

def append(): 
    file_name = name_entry.get() + ".txt"
    teksfile = name_entry2.get("1.0",tk.END)
    with open(file_name, "a") as file:
        file.write(teksfile)
    with open(file_name, "r") as g:
        r = g.read()

        name_entry2.delete("1.0", tk.END)
        name_entry3.delete("1.0", tk.END)
        name_entry3.insert(tk.END, r)

    messagebox.showinfo("INFO","Data Berhasil Ditambahkan")

def read(): 
    filename = name_entry.get() + ".txt"
    try:
        with open(filename, "r") as file:
            data = file.read()

        name_entry3.delete("1.0", tk.END)
        name_entry3.insert(tk.END, data)
     
    except FileNotFoundError:
    
        messagebox.showerror("Error", "File tidak ditemukan!")

    if not name_entry.get():
        messagebox.showwarning("WARNING", "Nama File belum diisi!")
    return


def update():
    file_name = name_entry.get() + ".txt"
    search_text = name_entry4.get().strip()
    update_text = name_entry5.get().strip()

    with open(file_name, "r") as t:
        data = t.read()

    if search_text in data:
        data = data.replace(search_text, update_text)

        with open(file_name, "w") as t:
            t.write(data)

        name_entry3.delete("1.0", "end")
        name_entry3.insert("end", data)
        messagebox.showinfo("INFO","Data Berhasil Diubah")
    else:
        messagebox.showerror("Error", "Data tidak ditemukan!")


def delete_text():
    file_name = name_entry.get() + ".txt"
    delete_text = name_entry6.get().strip()
    
    with open(file_name, "r") as f:
        lines = f.readlines()

    new_lines = []
    found = False

    for line in lines:
        if delete_text not in line:
            new_lines.append(line)
        else:
            found = True

    if found:
        with open(file_name, "w") as f:
            f.writelines(new_lines)

        name_entry3.delete("1.0", "end")
        name_entry3.insert("end", "".join(new_lines))
        messagebox.showinfo("INFO","Nama Berhasil Dihapus")

def delete_file():
    file_name = name_entry.get() + ".txt"

    if os.path.exists(file_name):
        os.remove(file_name)

        name_entry2.delete("1.0", tk.END)
        name_entry3.delete("1.0",tk.END)
        messagebox.showinfo("INFO","File Berhasil Dihapus")
    else:
        messagebox.showerror("Error", "Nama File tidak ditemukan!")

# FRONT
name_label = tk.Label(root,text ="Nama File :")
name_entry = tk.Entry(root)
name_label2 = tk.Label(root,text ="TEKS :").place(x=0, y=30)
name_entry2 = tk.Text(root, font=('arial',11,'normal'))
name_entry2.place(x=0, y=60,height=200,width=300)

tk.Button(root,text="Create",command=create).place(x=330, y=65)
tk.Button(root,text="Append",command=append).place(x=325, y=110)

name_label3 = tk.Label(root,text ="TAMPIL :").place(x=400, y=30)
name_entry3 = tk.Text(root, font=('arial',11,'normal'))
name_entry3.place(x=400, y=60,height=200,width=300)

tk.Button(root,text="Read",command=read).place(x=730, y=65)

name_label4 = tk.Label(root,text ="SEARCH TEXT :").place(x=0, y=300)
name_entry4 = tk.Entry(root, font=('arial',11,'normal'))
name_entry4.place(x=0, y=330)

name_label5 = tk.Label(root,text ="UPDATE TEXT :").place(x=200, y=300)
name_entry5 = tk.Entry(root, font=('arial',11,'normal'))
name_entry5.place(x=200, y=330)

tk.Button(root,text="Update",command=update).place(x=390, y=325)

name_label6 = tk.Label(root,text ="NAMA USER :").place(x=0, y=370)
name_entry6 = tk.Entry(root, font=('arial',11,'normal'))
name_entry6.place(x=0, y=400)

tk.Button(root,text="Delete", command=delete_text).place(x=200, y=395)

name_label7 = tk.Label(root,text ="NAMA FILE :").place(x=0, y=450)
name_entry7 = tk.Entry(root, font=('arial',11,'normal'))
name_entry7.place(x=0, y=480)

tk.Button(root,text="Remove", command=delete_file).place(x=200, y=475)


name_label.grid(row = 0, column = 0)
name_entry.grid(row = 0, column = 1)



root.mainloop()
