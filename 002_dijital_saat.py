import time
import tkinter as tk

root = tk.Tk()
root.title("002 - Dijital Saat")
lbl = tk.Label(root, font=("Helvetica", 36, "bold"), bg="black", fg="cyan", padx=25, pady=25)
lbl.pack(pady=20)

def guncelle():
    lbl.config(text=time.strftime("%H:%M:%S"))
    root.after(1000, guncelle)

guncelle()
root.mainloop()