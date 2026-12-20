import tkinter as tk

import time

from PIL import Image

from main import sorted_rows

import requests

root = tk.Tk()

scrn_width = 1920
scrn_height = 1080



canvas = tk.Canvas(root, width=scrn_width, height=scrn_height, bg="black")


scrn_width_increment = 1920/4
scrn_height_increment = scrn_height/10

for i in range(1,4):
    canvas.create_line(scrn_width_increment*i, 0, scrn_width_increment*i, scrn_height, fill="white", width=3)

for i in range(1,9):
    canvas.create_line(0, scrn_height_increment*i, scrn_width, scrn_height_increment*i, fill="white", width=3)

canvas.create_text(scrn_width_increment/2, scrn_height_increment/2, text = "Avgangstid", fill = "white", font =("Arial", 20, "bold"))
canvas.create_text((scrn_width_increment/2)*3, scrn_height_increment/2, text = "Rute/linje", fill = "white", font =("Arial", 20, "bold"))
canvas.create_text((scrn_width_increment/2)*5, scrn_height_increment/2, text = "Fra", fill = "white", font =("Arial", 20, "bold"))
canvas.create_text((scrn_width_increment/2)*7, scrn_height_increment/2, text = "Til", fill = "white", font =("Arial", 20, "bold"))


for row in sorted_rows:
    i = 1.5
    j = 0
    while i < 9.5:
        canvas.create_text(scrn_width_increment/2, 1+(scrn_height_increment)*i, text = sorted_rows[j][1], fill = "white", font =("Arial", 20, "bold"))
        canvas.create_text((scrn_width_increment/2)*3, 1+(scrn_height_increment)*i, text = sorted_rows[j][3] + ", " + sorted_rows[j][4], fill = "white", font =("Arial", 20, "bold"))
        canvas.create_text((scrn_width_increment/2)*5, 1+(scrn_height_increment)*i, text = sorted_rows[j][0], fill = "white", font =("Arial", 20, "bold"))
        canvas.create_text((scrn_width_increment/2)*7, 1+(scrn_height_increment)*i, text = sorted_rows[j][2], fill = "white", font =("Arial", 20, "bold"))
        i += 1
        j += 1




label = tk.Label(root, text="Kollektivtransport fra Lysehagan 67")


label.pack()
canvas.pack()


root.after(10000, root.destroy)

root.mainloop()


root = tk.Tk()

scrn_width = 1920
scrn_height = 1080



canvas = tk.Canvas(root, width=scrn_width, height=scrn_height, bg="black")    

label = tk.Label(root, text="Kollektivtransport fra Lysehagan 67")


label.pack()
canvas.pack()

root.mainloop()
    


