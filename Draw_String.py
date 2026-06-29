# ||--------------------{ Draw String }--------------------||

# ----------< Libraries >----------

import customtkinter as ctk
import tkinter as tk
import os
import numpy as np
from math import sqrt
from PIL import Image, ImageTk
from pyautogui import alert

# ----------< Initialize >----------

window = ctk.CTk()
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
CANVAS_SIZE = 750
size = 50
one_time_panel = False
window.update_idletasks()
scaling = ctk.ScalingTracker.get_window_scaling(window)
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = int(((screen_width / 2) - (SCREEN_WIDTH / 2)) * scaling)
y = int(((screen_height / 2) - (SCREEN_HEIGHT / 2)) * scaling)
window.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}+{x}+{y}")
window.resizable(False, False)
window.title("Draw String")
ctk.set_appearance_mode("system")

selected_color = "1"
canvas_data = None
photo_image = None
canvas_image = None

canvas = tk.Canvas(window, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white", highlightthickness=1, highlightbackground="saddle brown")

colors = {
    "0": "White",
    "1": "Black",
    "2": "Red",
    "3": "Green",
    "4": "Blue",
    "5": "Yellow",
    "6": "Orange",
    "7": "Purple",
    "8": "Cyan",
    "9": "Pink"
}

palette = {
    "0": np.array([255, 255, 255], dtype=np.uint8),
    "1": np.array([0, 0, 0], dtype=np.uint8),
    "2": np.array([255, 0, 0], dtype=np.uint8),
    "3": np.array([0, 255, 0], dtype=np.uint8),
    "4": np.array([0, 0, 255], dtype=np.uint8),
    "5": np.array([255, 255, 0], dtype=np.uint8),
    "6": np.array([255, 165, 0], dtype=np.uint8),
    "7": np.array([128, 0, 128], dtype=np.uint8),
    "8": np.array([0, 255, 255], dtype=np.uint8),
    "9": np.array([255, 192, 203], dtype=np.uint8),
}

# ----------< Draw Grid >----------

def update_canvas_image():
    global photo_image
    pil_image = Image.fromarray(canvas_data, "RGB")
    pil_image = pil_image.resize((CANVAS_SIZE, CANVAS_SIZE), Image.NEAREST)
    photo_image = ImageTk.PhotoImage(pil_image)
    if canvas_image is None:
        return
    canvas.itemconfig(canvas_image, image=photo_image)
    canvas.image = photo_image

def draw_grid(size, new_pixel_size):
    global grid_size, canvas_data, pixel_size, canvas_image
    grid_size = size
    pixel_size = new_pixel_size
    canvas.delete("all")
    canvas_data = np.zeros((size, size, 3), dtype=np.uint8)
    canvas_data[:, :] = palette["0"]
    pil_image = Image.fromarray(canvas_data, "RGB")
    pil_image = pil_image.resize((CANVAS_SIZE, CANVAS_SIZE), Image.NEAREST)
    photo = ImageTk.PhotoImage(pil_image)
    canvas_image = canvas.create_image(0, 0, anchor="nw", image=photo)
    canvas.image = photo
    for i in range(size + 1):
        line_coord = i * pixel_size
        canvas.create_line(line_coord, 0, line_coord, CANVAS_SIZE, fill="#ddd")
        canvas.create_line(0, line_coord, CANVAS_SIZE, line_coord, fill="#ddd")

def paint(event):
    x = int(event.x // pixel_size)
    y = int(event.y // pixel_size)
    if 0 <= x < grid_size and 0 <= y < grid_size:
        if check_var.get() == "on":
            target_color = canvas_data[y, x].copy()
            new_color = palette[selected_color]
            if np.array_equal(target_color, new_color):
                return
            stack = [(x, y)]
            while stack:
                current_x, current_y = stack.pop()
                if not (0 <= current_x < grid_size and 0 <= current_y < grid_size):
                    continue
                if not np.array_equal(canvas_data[current_y, current_x], target_color):
                    continue

                canvas_data[current_y, current_x] = new_color
                stack.append((current_x + 1, current_y))
                stack.append((current_x - 1, current_y))
                stack.append((current_x, current_y + 1))
                stack.append((current_x, current_y - 1))
        else:
            canvas_data[y, x] = palette[selected_color]
        update_canvas_image()

# ----------< Functions >----------

def Appearance(type):
    if type == "System theme":
        ctk.set_appearance_mode("system")
    elif type == "Light theme":
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

def size_Slider(value):
    size = int(value)
    size_label.configure(text="Size : " + str(size))
    pixel_size = CANVAS_SIZE / size
    draw_grid(size, pixel_size)

def main_click(type):
    if type == "Image => Numbers":
        img_To_str()
    else:
        str_To_img()

def go_Main_menu():
    start_Window()

def check_str():
    user_string = input_str.get().strip()
    if len(user_string) < 102 or len(user_string) > 9803 or not sqrt(len(user_string)-2).is_integer():
        alert(text='Invalid Input String', title='Error', button='OK')
        str_To_img()
        return
    else:
        for i in range(len(user_string)):
            if not user_string[i].isdigit():
                alert(text='Invalid Input String', title='Error', button='OK')
                str_To_img()
                return
    canvas_menu(10 * int(user_string[0]) + int(user_string[1]), user_string[2:])

def ok_Empty_canvas():
    canvas_menu(int(size_slider.get()), "empty")

def set_color(c):
    global selected_color
    selected_color = c
    selected_color_label.configure(text="Selected Colour : " + colors[c])

def clear_canvas():
    global canvas_data
    if canvas_data is None:
        return
    canvas_data[:, :] = palette["0"]
    update_canvas_image()  

def convert_To_digits():
    if canvas_data is None:
        return
    current_size = canvas_data.shape[0]
    image_string = str(current_size)
    color_to_digit = {tuple(value): key for key, value in palette.items()}
    for y in range(current_size):
        for x in range(current_size):
            pixel = tuple(canvas_data[y, x])
            image_string += color_to_digit[pixel]
    popup = tk.Toplevel()
    popup.title("Copy Image Numbers")
    popup.geometry("1000x700")
    popup.grab_set()
    text_area = tk.Text(popup, wrap="word", height=4, width=40)
    text_area.insert("1.0", image_string)
    text_area.config(state="disabled", bg=popup.cget("bg"), bd=0, highlightthickness=0)
    text_area.pack(padx=15, pady=15, fill="both", expand=True)
    close_button = tk.Button(popup, text="Close", command=popup.destroy)
    close_button.pack(pady=10)

def fill_canvas():
    return

def save_As_image():
    if canvas_data is None:
        return
    downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
    os.makedirs(downloads_folder, exist_ok=True)
    save_path = os.path.join(downloads_folder, "canvas_image.png")
    pil_image = Image.fromarray(canvas_data, "RGB")
    pil_image.save(save_path)
    alert(text=f'Canvas saved in Downloads folder', title='Saved', button='OK')

# ----------< Window GUI's >----------

def start_Window():
    img_to_str.place(relx=0.5, rely=0.5, anchor="center")
    img_to_str.set("null")
    canvas.place_forget()
    tool_frame.place_forget()
    size_label.place_forget()
    size_slider.place_forget()
    go_main_menu.place_forget()
    input_str.place_forget()
    ok_input_str.place_forget()
    ok_empty_canvas.place_forget()
    selected_color_label.place_forget()
    clear_canvas_button.place_forget()
    convert_to_digits.place_forget()
    fill_button.place_forget()
    save_as_image_button.place_forget()

def img_To_str():
    go_main_menu.place(x=900, y=650, anchor="center")
    img_to_str.place_forget()
    canvas.place(x=10,y=SCREEN_HEIGHT+165,anchor="sw")
    size_slider.place(x=900,y=300, anchor="center")
    size_label.place(x=900,y=250, anchor="center")
    size_slider.set(50)
    size_label.configure(text="Size : 50")
    draw_grid(50, CANVAS_SIZE / 50)
    input_str.place_forget()
    ok_input_str.place_forget()
    ok_empty_canvas.place(x=900, y=400, anchor="center")
    selected_color_label.place_forget()
    clear_canvas_button.place_forget()
    convert_to_digits.place_forget()
    fill_button.place_forget()
    save_as_image_button.place_forget()

def str_To_img():
    input_str.delete(0, "end")
    canvas.place_forget()
    tool_frame.place_forget()
    size_label.place_forget()
    size_slider.place_forget()
    go_main_menu.place(x=600, y=650, anchor="center")
    img_to_str.place_forget()
    ok_empty_canvas.place_forget()
    input_str.place(x=600, y=300, anchor="center")
    ok_input_str.place(x=600, y=400, anchor="center")
    selected_color_label.place_forget()
    clear_canvas_button.place_forget()
    convert_to_digits.place_forget()
    fill_button.place_forget()
    save_as_image_button.place_forget()

def canvas_menu(size, string):
    global one_time_panel
    global selected_color
    size_label.place_forget()
    size_slider.place_forget()
    img_to_str.place_forget()
    ok_empty_canvas.place_forget()
    input_str.place_forget()
    ok_input_str.place_forget()
    clear_canvas_button.place(x=730, y=400, anchor="center")
    save_as_image_button.place(x=900, y=600, anchor="center")
    go_main_menu.place(x=900, y=650, anchor="center")
    canvas.place(x=10,y=SCREEN_HEIGHT+165,anchor="sw")
    convert_to_digits.place(x=900, y=550, anchor="center")
    fill_button.place(x=730, y=350, anchor="center")
    draw_grid(size, CANVAS_SIZE / size)
    canvas.bind("<Button-1>", paint)
    canvas.bind("<B1-Motion>", paint)
    tool_frame.place(x=950, y=350, anchor="e")
    selected_color = "0"
    selected_color_label.configure(text="Selected Colour : " + colors[selected_color])
    selected_color_label.place(x=800, y=100)
    if one_time_panel == False:
        one_time_panel = True
        for k, v in colors.items():
            row_frame = ctk.CTkFrame(tool_frame, fg_color="transparent")
            row_frame.pack(fill="x", pady=3)
            btn = ctk.CTkButton(
                row_frame,
                text="",
                fg_color=v,
                command=lambda c=k: set_color(c),
                width=50
            )
            btn.pack(side="left", padx=(0, 10))
            lbl = ctk.CTkLabel(
                row_frame,
                text=v
            )
            lbl.pack(side="left")
    clear_canvas()
    if string != "empty":
        for index, char in enumerate(string):
            x = index % size
            y = index // size
            canvas_data[y, x] = palette[char]
        update_canvas_image()

# ----------< Main Code >----------
if __name__ == "__main__":
    heading_label = ctk.CTkLabel(window, text="Draw String", font=("Arial", 30))
    heading_label.place(relx=0.5, y=30, anchor="center")
    appearance = ctk.CTkSegmentedButton(window, values=["System theme", "Light theme", "Dark theme"], command=Appearance)
    appearance.set("System theme")
    appearance.place(x=10, y=10, anchor = "nw")
    go_main_menu = ctk.CTkButton(window, text="Main menu", font=("Arial", 20), command=go_Main_menu)
    img_to_str = ctk.CTkSegmentedButton(window, values=["Image => Numbers", "Numbers => Image"], corner_radius=30, border_width=5, fg_color="saddle brown", width=800, height=200, dynamic_resizing=False, font=("Arial", 30), command=main_click)
    size_slider = ctk.CTkSlider(window, from_=10, to=99, command=size_Slider)
    size_label = ctk.CTkLabel(window, text="Size : 50", font=("Arial", 20))
    input_str = ctk.CTkEntry(window, placeholder_text="Enter Input String", width=1000, height=50)
    ok_input_str = ctk.CTkButton(window, text="OK", font=("Arial", 20), command=check_str)
    ok_empty_canvas = ctk.CTkButton(window, text="OK", font=("Arial", 20), command=ok_Empty_canvas)
    tool_frame = ctk.CTkFrame(window)
    selected_color_label = ctk.CTkLabel(window, text="Selected Colour : White", font=("Arial", 20))
    clear_canvas_button = ctk.CTkButton(window, text="Clear All", font=("Arial", 20), command=clear_canvas)
    convert_to_digits = ctk.CTkButton(window, text="Convert to Digits", font=("Arial", 20), command=convert_To_digits)
    check_var = tk.StringVar(value="off")
    fill_button = checkbox = ctk.CTkCheckBox(window, text="Fill White Squares", command=fill_canvas,variable=check_var, onvalue="on", offvalue="off")
    save_as_image_button = ctk.CTkButton(window, text="Save as Image", font=("Arial", 20), command=save_As_image)

    start_Window()
    window.mainloop()

# --------------------< END >--------------------