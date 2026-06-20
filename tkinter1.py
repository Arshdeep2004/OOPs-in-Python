# import tkinter as tk 
# root=tk.Tk()
# root.title("My First tkinter Window")
# root.geometry("500x400")
# label=tk.Label(root,text="My first Label")
# label.pack()


# def display():
#     print("Hello")
# button=tk.Button(root,text="Click me",command=display)  
# button.pack()

# entry=tk.Entry(root)
# entry.pack()

# def show_text():
#     text=entry.get()
#     label.config(text=text)
# button=tk.Button(root,text="show",command=show_text)  
# button.pack()
 
# label=tk.Label(root,text="")
# label.pack()

# root.mainloop()



# CALCULATOR BY TKINTER=================================================================================
# import tkinter as tk 
# root=tk.Tk()
# root.title("Calculator")
# root.geometry("500x400")
# label=tk.Label(root,text="Calculator")
# label.pack()

# entry1=tk.Entry(root)
# entry1.pack()
# entry2=tk.Entry(root)
# entry2.pack()

# def add():
   
#     a=int(entry1.get())
#     b=int(entry2.get())
#     result.config(text=a+b)
# button=tk.Button(root,text="ADD",command=add)  
# button.pack()

# def substract():
#     a=int(entry1.get())
#     b=int(entry2.get())
#     result.config(text=a-b)
# button=tk.Button(root,text="SUBSTRACT",command=substract)  
# button.pack()


# def multiply():
#     a=int(entry1.get())
#     b=int(entry2.get())
#     result.config(text=a*b)
# button=tk.Button(root,text="MULTIPLY",command=multiply)  
# button.pack()

# def divide():
#     a=int(entry1.get())
#     b=int(entry2.get())
#     result.config(text=a/b)
# button=tk.Button(root,text="DIVIDE",command=divide)  
# button.pack()
# result=tk.Label(root,text="")
# result.pack()

# root.mainloop()

#==============================================================================================
# import tkinter as tk
# from tkinter import messagebox
# root=tk.Tk()
# root.title("My First tkinter Window")
# root.geometry("500x400")
# def show():
#     # messagebox.showinfo("Message","welcome!")
#     # messagebox.showerror("Error","something went wrong!")
#     messagebox.showwarning("Warning","Be Careful!")

# btn= tk.Button(root, text="show" , command=show)   
# btn.pack()
# root.mainloop() 

#==============================================================================================
# import tkinter as tk
# root=tk.Tk()
# root.title("My First tkinter Window")
# root.geometry("500x400")
# label=tk.Label(root,text="My First Label", font=("Arial",20),fg="red" , bg="yellow")
# label.pack()
# root.mainloop() 

#====================================================================================
# import tkinter as tk
# root=tk.Tk()
# root.title("My First tkinter Window")
# root.geometry("500x400")
# tk.Label(root,text="First Name").grid(row=0, column=0, padx=10, pady=10)
# tk.Entry(root,width=30).grid(row=0, column=1, padx=10, pady=10)
# tk.Label(root,text="Last Name").grid(row=1, column=0, padx=10, pady=10)
# tk.Entry(root,width=30).grid(row=1, column=1, padx=10, pady=10)

# text_box= tk.Text(root, width=30 ,height=3)
# text_box.grid(row=2, column=1)
# def display():
#     print("Hello")
# button=tk.Button(root,text="Click me",command=display) 
# button.place(x=400, y=500)



# root.mainloop() 