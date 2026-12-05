import random
import tkinter as tk 
import random
import keys as k
import json
import os

# كلاس العملة
class coin():
    def __init__(self , r , cx , cy , color , canvas):
        self.r = r
        self.x = cx
        self.y = cy
        self.color =color
        self.canv = canvas
        
        
    def create(self) :

        self.obj = self.canv.create_oval(
                self.x - self.r , self.y - self.r,
                self.x + self.r , self.y + self.r,
                fill=self.color
            )
    def appeare (self):
        self.x = random.randint(self.r , 600-self.r)
        self.y = random.randint(20+self.r , 400-self.r)
        self.canv.coords(
            self.obj, 
            self.x - self.r , self.y - self.r,
            self.x + self.r , self.y + self.r
        )
    def state(self,**update):
        self.canv.itemconfig(self.obj,update)
    
    def move_to(self, pox, poy, speed):
        dx = pox - self.x
        dy = poy - self.y
        distance = (dx**2 + dy**2) ** 0.5

        if distance == 0:
            return

        step_x = dx / distance * speed
        step_y = dy / distance * speed

        def move():
            nonlocal distance
            if distance <= speed:
                self.x = pox
                self.y = poy
            else:
                self.x += step_x
                self.y += step_y
                distance -= speed

            self.canv.coords(
                self.obj,
                self.x - self.r, self.y - self.r,
                self.x + self.r, self.y + self.r
            )

            if distance > 0:
                self.canv.after(16, move)  # ≈ 60 FPS

        move()

# كلاس اللعبة
class game():
    def __init__(self,window,canvas,time:int,speed:int,file="scores.json"):
        self.file = file
        self.windo = window
        self.canv = canvas
        self.cntr= {k.sp:speed,
       k.sc:0,
       k.st_ga:False,
       k.mo_tmr:None,
       k.ti:time,
       k.ga_ove:False
       }
        
        
        # if not hasattr(self,k.sc) :
            # self.score = []
    
    def set_timer(self):
        self.timer = self.canv.create_text(
            300,20,
            text= self.cntr[k.ti],
            fill="white",
            font=("Arial",15)
            )
        
    def set_score_label(self):
        self.score_labe = self.canv.create_text(10,10,
                                anchor="nw",
                                text=f"النقاط :{self.cntr[k.sc]}",
                                fill= "white",
                                font=("Arial",16))
        
    def set_coin(self):
        self.coin= coin(20,300,200,"yellow",self.canv)
        self.coin.create()

    def move(self):
        if self.cntr[k.ga_ove] : return #game over
        # print("-1") مجرد تأكيد على عمل الكود
        #تحديث النقاط
        self.cntr[k.sc]-= 1
        self.canv.itemconfig(self.score_labe,text =f"النقاط :{self.cntr[k.sc]}")
        # لو ما ضغطش اللاعب، نحرك العملة 
        self.coin.appeare()
        # استدعاء move كل 900ms
        self.cntr[k.mo_tmr]= self.windo.after(self.cntr[k.sp],self.move)

    def timer_method(self):
        if self.cntr[k.ga_ove]: return
        self.cntr[k.ti]-=1
        self.canv.itemconfig(self.timer,text =self.cntr[k.ti])
        self.windo.after(1000,self.timer_method)
        if self.cntr[k.ti] ==0 :
            self.game_over()

    def coin_click(self,event):
        if self.cntr[k.ga_ove] : return #game over

    # نقل العملة فورًا
        self.coin.appeare()
    # الغاء منبه "move"
        if self.cntr[k.mo_tmr] is not None:
            self.windo.after_cancel(self.cntr[k.mo_tmr])
    #بدء اللعبه عند الضغط على العملة
        if not self.cntr[k.st_ga] :
            self.cntr[k.st_ga]=True
            self.timer_method()
        else:
    #   تحديث النقاط
            self.cntr[k.sc]+= 1
            self.canv.itemconfig(self.score_labe,text =f"النقاط :{self.cntr[k.sc]}")
            # print("+1")  # مجرد تأكيد الضغط
        self.cntr[k.mo_tmr] = self.windo.after(self.cntr[k.sp],self.move) # اعلدة ضبط منبة "move"

    def game_over(self):
        self.cntr[k.ga_ove]=True
        if self. cntr[k.mo_tmr] is not None :  self.windo.after_cancel(self.cntr[k.mo_tmr])
        self.coin.state(state="hidden")
        self.canv.create_text(
            300,200,
            text="Game Over",
            fill="red",
            font=("Sitka text",70,"bold")
            )
        
    def set_all_ui(self):
        self.set_score_label()
        self.set_coin()
        self.set_timer()

    def disappear_all(self):
        self.coin.state(state="hidden")
        self.canv.itemconfig(self.score_labe, state="hidden")
        self.canv.itemconfig(self.timer,state="hidden")

    def appear_all(self):
        self.coin.state(state="normal")
        self.canv.itemconfig(self.score_labe, state="normal")
        self.canv.itemconfig(self.timer,state="normal")

