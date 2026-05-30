import tkinter as tk
from tkinter.colorchooser import askcolor
import random




pen_size = 5
color = "black"
old_x = None
old_y = None
eraser_status = False
spray_status = False
active_button = None



def set_up():
    global pen_size, active_button

    pen_size = pen_size_button.get()
    active_button = pen_button

    drawing_area.bind("<B1-Motion>", paint)
    drawing_area.bind("<ButtonRelease>", reset)


def reset(event):
    global old_x, old_y

    old_x = None
    old_y = None


def change_active_button(button, eraser_mode = False, spray_mode = False):
    global active_button, eraser_status, spray_status

    active_button.config(relief = tk.SUNKEN)
    button.config(relief = tk.GROOVE)

    active_button = button
    eraser_status = eraser_mode
    spray_status = spray_mode


def use_pen():
    change_active_button(pen_button)

def use_brush():
    change_active_button(brush_button)

def use_spray():
    change_active_button(spray_button, spray_mode = True)

def choose_color():
    global color, eraser_status, spray_status
    eraser_status = False
    spray_status = False
    color = askcolor(color = color)[1]



def use_eraser():
    change_active_button(eraser_button, eraser_mode = True)


def spray(new_x, new_y, color, pen_size):
    density = pen_size * 2
    for i in range(density):
        dx = random.randint(-pen_size, pen_size)
        dy = random.randint(-pen_size, pen_size)
        drawing_area.create_oval(new_x + dx, new_y + dy, new_x + dx + 1, new_y + dy + 1, fill = color, outline = color)


def paint(event):
    global old_x, old_y, pen_size, color, eraser_status, spray_status
    pen_size = pen_size_button.get()
    
    #ternary operators- variable gives true or false, write down what value is when true, the condition you are checking, and then else
    color = "white" if eraser_status else color
    if spray_status:
        spray(event.x, event.y, color, pen_size)
    
    else:
        if old_x and old_y:
            drawing_area.create_line(old_x, old_y, event.x, event.y, width = pen_size, fill = color)

    old_x, old_y = event.x, event.y


        













window = tk.Tk()
window.geometry("800x700")
window.config(bg = "white")
window.title("Paint App")


window.rowconfigure(1, weight= 1)
window.columnconfigure(1, weight = 1)
window.columnconfigure(2, weight = 1) #every row and column should stretch as window stretches


tools_frame = tk.Frame(window, bg = "grey", bd = 3)
tools_frame.grid(row = 1, column = 1, sticky = "nsew")

drawing_frame = tk.Frame(window, bg = "white", bd = 3)
drawing_frame.grid(row = 1, column = 2, sticky = "nsew")


pen_button = tk.Button(tools_frame, text = "Pen", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18), command = use_pen)
pen_button.pack(pady = 40)

brush_button = tk.Button(tools_frame, text = "Brush", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18), command = use_brush)
brush_button.pack(pady = 40)

spray_button = tk.Button(tools_frame, text = "Spray", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18), command = use_spray)
spray_button.pack(pady = 40)

color_button = tk.Button(tools_frame, text = "Color", bg = "white", fg = "black", bd = 3, relief= tk.SUNKEN, font = ("Ariel", 18), command = choose_color)
color_button.pack(pady = 40)

eraser_button = tk.Button(tools_frame, text = "Eraser", bg = "white", fg = "black", bd = 3, relief= tk.SUNKEN, font = ("Ariel", 18), command = use_eraser)
eraser_button.pack(pady = 40)

pen_size_button = tk.Scale(tools_frame, from_ = 1, to = 10, orient = tk.HORIZONTAL)
pen_size_button.pack(pady = 40)



drawing_area = tk.Canvas(drawing_frame, bg = "white", width = 650, height = 800)
drawing_area.pack(fill = tk.BOTH, expand= True) # expand true allows to expand, fill tells in which direction (in this case both)


set_up()





window.mainloop()
