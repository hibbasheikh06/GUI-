import tkinter as tk
from tkinter import Button

window = tk.Tk()
window.geometry("300x200")
label = tk.Label(window, text="Hello, Tkinter", fg="white", bg="purple", padx=10,pady=5)
label.pack()

def change_bg():
    current_bg=window.cget("bg")
    if current_bg == "red":
       window.config(bg="green")
       button.config(bg="green")
    else:
       window.config(bg="red")
       button.config(bg="red")
button=tk.Button(window, text="click me",bg="red", command=change_bg)
button.pack(padx=10,pady=5)
window.mainloop()



# import tkinter as tk
# window = tk.Tk()
# window.geometry("300x200")
# lable = tk.Label(window, text="Initial Text")
# lable.pack()
# current_text = lable.cget("text")
# print(f"current text:{current_text}")
# current_bg = lable.config()["bg"][-1]
# print(f"current background:{current_bg}")
# def change_bg():
#     global current_bg
#     current_bg = "red"
#     lable.config(bg=current_bg)
# window.mainloop()