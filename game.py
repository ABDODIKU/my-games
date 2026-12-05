import tkinter as tk 
import keys as k
from game_sys import game
import json

# 1️⃣ إنشاء نافذة
window = tk.Tk()
window.title("اول لعبة ليا")
window.geometry("600x400")

# 2️⃣ مساحة الرسم
canvas = tk.Canvas(window, width=600, height=400, bg="black")
canvas.pack()
game = game(window,canvas,10,900)
game.set_all_ui()


canvas.tag_bind(game.coin.obj, "<Button-1>", game.coin_click)


window.mainloop()
