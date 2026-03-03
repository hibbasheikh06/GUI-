import tkinter as tk

window = tk.Tk()
window.title("My first GUI")
window.geometry("300x200")

label_username = tk.Label(window, text="Username", font=("Arial", 20))
label_username.pack()
label_Hiba=tk.Label(window, text="Hiba", font=("Arial", 20), fg="white", bg="purple")
label_Hiba.pack()
def button_click():
 print("Button clicked")
button=tk.Button(window, text="Click me", command=button_click)
button.pack()
def login_sucessfully():
  print("login sucessfully!")
button = tk.Button(window, text="login", command=login_sucessfully)
button.pack()

def logout_sucessfully():
  print("logout sucessfully!")
button = tk.Button(window, text="logout", command=logout_sucessfully)
button.pack()

def get_text():
    input_text = entry.get()
    print("get text",input_text)

entry = tk.Entry(window, width=30)
entry.pack()
window.mainloop()
