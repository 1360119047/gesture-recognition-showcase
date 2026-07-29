"""
teensy  GUI 
"""
import tkinter as tk
import serial
import uifd as fd
from tkinter import messagebox
import re

# Create a Tkinter window
root = tk.Tk()
root.title("File Management")
root.geometry("800x600")

# Create a listbox to display the files
file_list = tk.Listbox(root, height=30, width=100)
file_list.pack()
adress_list = []

# set up
ser = fd.setup()

def findpath(select):
    # get index number
    # select = file_list.curselection()
    index = select[0]
    
    # get file name and address
    line = file_list.get(index)
    words = re.findall(r'\S+', line)
    filname = words[0]
    address = adress_list[index]
    
    # check if is a folder or not a file
    if "/" in filname or "." not in filname:  
        messagebox.showinfo("messagebox", "sorry this not a vaild file to download or deleted.") 
        return False,False
        
    # check if the filepath is contain the file name
    if filname not in address:  
        messagebox.showinfo("messagebox", "filepath is not correcr.") 
        return False,False
    
    return index,address
    
def copy():
    address = findpath(file_list.curselection())[1]
    if address == False:
        return
    
    # do download
    try:
        fd.copy_mode(ser,address)
    except: 
        messagebox.showinfo("messagebox", "fail download file.") 
        return
    
def delete():
    tuple = findpath(file_list.curselection())
    index = tuple[0]
    address = tuple[1]
    
    if address == False:
       return
    
    # do download
    try:
        fd.delete_mode(ser,address)
        global adress_list
        adress_list = []
        list_files()
        # adress_list.pop(index)
        # file_list.delete(index)
        
    except: 
        messagebox.showinfo("messagebox", "fail deleted file.") 
        return

# Function to list files from Teensy and display buttons
# def list_files():
def list_files():
    
    file_list.delete(0, tk.END)  # Clear the list
    
    # recive string
    txt = fd.print_mode(ser)
    
    # # Open the file 
    # with open("output.txt", "r") as file:
    #     txt = file.read()
    
    lines = txt.splitlines()
    # Receive and display files from Teensy
    head = ""
    
    for line in lines:
        
        # is a folder
        if "/" in line:
            head = ""
            words = re.findall(r'\S+', line)
            head += words[0]
            adress_list.append(head)
            file_list.insert(tk.END, line)
        elif ":" in line:
            words = re.findall(r'\S+', line)
            filname = words[0]
            adress_list.append(head + filname)
            file_list.insert(tk.END, line)
        else:
            print(line + "is a wrong format")
        

# Create a button to list files
list_button = tk.Button(root, text="List Files", command=lambda: list_files())
list_button.pack(side="top")


# ---------button----------------
# Create a frame to contain the copy and delete buttons
button_frame = tk.Frame(root)
button_frame.pack()

# Create the "Copy" button and place it in the frame
copy_button = tk.Button(button_frame, text="Copy", command=copy)
copy_button.pack(side="left", padx=10)  # Adjust the padx value for spacing

# Create the "Delete" button and place it in the frame
delete_button = tk.Button(button_frame, text="Delete", command=delete)
delete_button.pack(side="left", padx=10)  # Adjust the padx value for spacing
# ---------button----------------


# Start the Tkinter main loop
root.mainloop()


