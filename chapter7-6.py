import tkinter
import random
import pygame

# ---------- 定数 ----------
WIDTH, HEIGHT = 480, 720
COM_MAX = 1

# ---------- 変数 ----------
bg_y = 0
pl_x = 0
pl_y = 0
com_x = [0]*COM_MAX
com_y = [0]*COM_MAX
scene = "タイトル"
score = 0
hisco = 5000

# ---------- 効果音 ----------
pygame.mixer.init()

explosion = pygame.mixer.Sound("D:/python/爆発2.mp3")
emergency = pygame.mixer.Sound("D:/python/emergency.mp3")

explosion.set_volume(0.6)
emergency.set_volume(0.8)

# ---------- 初期配置 ----------
def set_car():
    global pl_x, pl_y
    pl_x = int(WIDTH/2)
    pl_y = int(HEIGHT/2)
    for i in range(COM_MAX):
        com_x[i] = 172 + 46*(i % 4)
        com_y[i] = 560 + 60*int(i / 4)

# ---------- マウス移動 ----------
def move(e):
    global pl_x, pl_y
    if scene == "ゲーム":
        pl_x = int(0.8*pl_x + 0.2*e.x)
        pl_y = int(0.8*pl_y + 0.2*e.y)
        if pl_x < 160: pl_x = 160
        if pl_x > 320: pl_x = 320

# ---------- クリック ----------
def click(e):
    global scene, score
    if scene == "タイトル":
        scene = "ゲーム"
        score = 0
    elif scene == "ゲームオーバー":
        set_car()
        scene = "タイトル"

# ---------- 文字表示 ----------
def text(x, y, txt, siz, col):
    fnt = ("Times New Roman", siz)
    cvs.create_text(x+1, y+1, text=txt, font=fnt, fill="black")
    cvs.create_text(x, y, text=txt, font=fnt, fill=col)

# ---------- メインループ ----------
def main():
    global bg_y, scene, score, hisco
    cvs.delete("all")

    bg_y = (bg_y + 30) % HEIGHT
    cvs.create_image(240, bg_y-360, image=bg)
    cvs.create_image(240, bg_y+360, image=bg)

    cvs.create_image(pl_x, pl_y, image=mycar)

    for i in range(COM_MAX):
        if scene == "ゲーム":
            com_y[i] += 5 + i % 5
            if com_y[i] > HEIGHT + 40:
                com_x[i] = random.randint(160, 320)
                com_y[i] = -60

            dx = abs(com_x[i] - pl_x)
            dy = abs(com_y[i] - pl_y)

            if dx < 26 and dy < 44:
                explosion.play()
                emergency.play()
                scene = "ゲームオーバー"

        cvs.create_image(com_x[i], com_y[i], image=comcar)

    if scene == "タイトル":
        text(240, 240, "Car Race", 60, "red")
        text(240, 480, "Click to start.", 28, "lime")
        bg_y = (bg_y + 2) % HEIGHT

    elif scene == "ゲーム":
        score += 10
        if score > hisco:
            hisco = score

    elif scene == "ゲームオーバー":
        cvs.create_image(pl_x, pl_y, image=mycar2)
        text(240, 320, "GAME OVER", 40, "red")

    text(120, 20, "SCORE " + str(score), 24, "cyan")
    text(360, 20, "HI " + str(hisco), 24, "yellow")

    root.after(33, main)

# ---------- Tkinter ----------
root = tkinter.Tk()
root.title("Car Race")
root.resizable(False, False)
root.bind("<Motion>", move)
root.bind("<Button>", click)

cvs = tkinter.Canvas(width=WIDTH, height=HEIGHT)
cvs.pack()

# ---------- 画像 ----------
bg = tkinter.PhotoImage(file="image/bg.png")
mycar = tkinter.PhotoImage(file="image/car_red.png")
mycar2 = tkinter.PhotoImage(file="image/car_red2.png")
comcar = tkinter.PhotoImage(file="image/car_yellow.png")

set_car()
main()
root.mainloop()
