import tkinter
import random

WIDTH,HEIGHT = 480,720
bg_y = 0
pl_x = int(WIDTH/2)
pl_y = int(HEIGHT/2)
com_x = int(WIDTH/2)
com_y = 0

def move(e):
    global pl_x, pl_y
    pl_x = int(0.8*pl_x+0.2*e.x)
    pl_y = int(0.8*pl_y+0.2*e.y)
    #pl_x = e.x
    #pl_y = e.y
    if pl_x<160: pl_x = 160
    if pl_x>320: pl_x = 320

def main():
    global bg_y
    global com_x,com_y
    bg_y = (bg_y+15)%HEIGHT
    cvs.delete("all")
    cvs.create_image(240, bg_y-360, image=bg)
    cvs.create_image(240, bg_y+360, image=bg)
    cvs.create_image(pl_x,pl_y,image=mycar)
    com_y = com_y + 5
    if com_y>HEIGHT+40:
        com_x = random.randint(160,320)
        com_y = -60
    cvs.create_image(com_x,com_y,image=comcar)
    dx = abs(com_x-pl_x)
    dy = abs(com_y-pl_y)
    if dx<26 and dy<44:
        cvs.create_rectangle(pl_x-16,pl_y-24,pl_x+16,pl_y+24,fill="white")
    root.after(33,main)
    
root = tkinter.Tk()
root.bind("<Motion>",move)
cvs = tkinter.Canvas(width=WIDTH, height=HEIGHT)
cvs.pack()
bg = tkinter.PhotoImage(file="image/bg.png")
mycar = tkinter.PhotoImage(file="image/car_red.png")
comcar = tkinter.PhotoImage(file="image/car_yellow.png")
main()
root.mainloop()