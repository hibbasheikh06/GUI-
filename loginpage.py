import tkinter as tk

window = tk.Tk()
window.title("My first GUI")
window.geometry("300x200")

label_Login = tk.Label(window, text="Login", font=("Arial", 20), fg="white", bg="purple")
label_Login.pack()

label_Username = tk.Label(window, text="Username", font=("Arial", 10))
label_Username.pack()

def get_text():
    input_text = entry.get()
    print("get text",input_text)

entry = tk.Entry(window, width=30)
entry.pack()

label_Password= tk.Label(window, text="Password")
label_Password.pack()
entry = tk.Entry(window, width=30)
entry.pack()
def get_text():
    input_text = entry.get()
    print("get text",input_text)

entry = tk.Entry(window, width=30)

def button_click():
 print("Button clicked")
button=tk.Button(window, text="Click me", command=button_click)
button.pack()
window.mainloop()