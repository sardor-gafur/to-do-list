import tkinter as tk
import tkinter.font as tkfont # Shriftlar bilan ishlash uchun

# Oyna yaratamiz
app = tk.Tk()
app.title("Mening To-Do Listim")
app.geometry("350x520") # Muxr sig'ishi uchun bo'yini biroz baland qildik
app.config(bg="#f0f0f0")

# --- Shriftlarni sozlash ---
# Oddiy shriftlar
normal_font = ("Arial", 12)
bold_font = ("Arial", 10, "bold")
title_font = ("Arial", 16, "bold")

# !!! DIQQAT: Chiroyli yozma (muxr) shrift !!!
# Kompyuteringizda "Lucida Handwriting" bo'lmasa, uni "Comic Sans MS" yoki "Arial"ga almashtiradi
seal_font = tkfont.Font(family="Lucida Handwriting", size=14, weight="bold", slant="italic")


# Vazifa qo'shish funksiyasi
def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(tk.END, f"• {task}")
        entry.delete(0, tk.END)

# Vazifani o'chirish funksiyasi
def delete_task():
    try:
        selected_index = listbox.curselection()[0]
        listbox.delete(selected_index)
    except IndexError:
        pass


# --- EKRAN ELEMENTLARI ---

# Sarlavha
title_label = tk.Label(app, text="Rejalarim", font=title_font, bg="#f0f0f0", fg="#333333")
title_label.pack(pady=10)

# Vazifa kiritish oynasi
entry = tk.Entry(app, font=normal_font, width=25)
entry.pack(pady=10)

# Tugmalar freymi
btn_frame = tk.Frame(app, bg="#f0f0f0")
btn_frame.pack(pady=5)

# Qo'shish tugmasi
add_btn = tk.Button(btn_frame, text="Qo'shish", font=bold_font, bg="#4CAF50", fg="white", command=add_task)
add_btn.pack(side=tk.LEFT, padx=5)

# O'chirish tugmasi
del_btn = tk.Button(btn_frame, text="O'chirish", font=bold_font, bg="#f44336", fg="white", command=delete_task)
del_btn.pack(side=tk.LEFT, padx=5)

# Vazifalar ko'rinadigan ro'yxat
listbox = tk.Listbox(app, font=normal_font, width=28, height=12, selectbackground="#a6a6a6")
listbox.pack(pady=15)


# ==========================================
# !!! YANGI QISM: SIZNING MUXRINGIZ !!!
# ==========================================

# Muxr chizig'i (ajratib turish uchun)
separator = tk.Frame(app, height=2, bd=1, relief=tk.SUNKEN, bg="#d0d0d0")
separator.pack(fill=tk.X, padx=20, pady=(10, 5))

# Muxr matni: "Gafurov"
seal_label = tk.Label(
    app,
    text="Gafurov", # Muxringiz matni
    font=seal_font,    # Yuqorida yaratilgan chiroyli shrift
    bg="#f0f0f0",
    fg="#8e44ad"       # To'q binafsha rang (muxrsimon ko'rinishi uchun)
)
seal_label.pack(pady=(0, 10)) # Pastdan biroz joy qoldiramiz

# Dasturni ishga tushirish
app.mainloop()