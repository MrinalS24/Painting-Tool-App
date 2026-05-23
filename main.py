import tkinter as tk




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


def chnage_active_button(button, eraser_mode = False, spray_mode = False):
    global active_button, eraser_status, spray_status

    active_button.config(relief = tk.SUNKEN)
    button.config(relief = tk.GROOVE)

    active_button = button
    eraser_status = eraser_mode
    spray_status = spray_mode


def paint(event):
    pass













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


pen_button = tk.Button(tools_frame, text = "Pen", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18))
pen_button.pack(pady = 40)

brush_button = tk.Button(tools_frame, text = "Brush", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18))
brush_button.pack(pady = 40)

spray_button = tk.Button(tools_frame, text = "Spray", bg = "white", fg = "black", bd = 3, relief = tk.SUNKEN, font = ("Ariel", 18))
spray_button.pack(pady = 40)

pencil_button = tk.Button(tools_frame, text = "Pencil", bg = "white", fg = "black", bd = 3, relief= tk.SUNKEN, font = ("Ariel", 18))
pencil_button.pack(pady = 40)

eraser_button = tk.Button(tools_frame, text = "Eraser", bg = "white", fg = "black", bd = 3, relief= tk.SUNKEN, font = ("Ariel", 18))
eraser_button.pack(pady = 40)

pen_size_button = tk.Scale(tools_frame, from_ = 1, to = 10, orient = tk.HORIZONTAL)
pen_size_button.pack(pady = 40)



drawing_area = tk.Canvas(drawing_frame, bg = "white", width = 650, height = 800)
drawing_area.pack(fill = tk.BOTH, expand= True) # expand true allows to expand, fill tells in which direction (in this case both)








window.mainloop()