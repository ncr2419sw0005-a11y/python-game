import tkinter as tk
import random
import time

# ----------------- 定数 -----------------
WIDTH = 600
HEIGHT = 550
LIMIT = 40  # 制限時間（秒）

# ----------------- グローバル変数 -----------------
scene = "タイトル"
answer = ""
start_time = 0
timer_running = False

# ----------------- 問題生成 -----------------
def make_quiz():
    global answer
    data = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    x = random.randint(0, 25)
    answer = data.pop(x)

    shuffled = []
    while data:
        i = random.randint(0, len(data)-1)
        shuffled.append(data.pop(i))

    mixed = []
    for d in shuffled:
        mixed.append(d.lower() if random.randint(0,1) else d)

    return "".join(mixed)

# ----------------- ゲーム開始 -----------------
def start_game():
    global scene, start_time, timer_running

    scene = "クイズ"
    lbl_title.config(text="欠けている文字は？")
    lbl_quiz.config(text=make_quiz())
    lbl_timer.config(text=f"残り {LIMIT} 秒")

    # タイトル画面用ボタンとアルファベット表示を消す
    title_frame.pack_forget()
    alphabet_frame.pack_forget()

    # 入力欄、タイマー、クイズ画面用ボタンを表示
    entry.pack(pady=10)
    lbl_timer.pack()
    quiz_btn_frame.pack(pady=20)

    entry.delete(0, tk.END)
    entry.focus()

    start_time = time.time()
    timer_running = True
    update_timer()

# ----------------- タイマー更新 -----------------
def update_timer():
    if not timer_running or scene != "クイズ":
        return

    elapsed = int(time.time() - start_time)
    remain = LIMIT - elapsed

    if remain <= 0:
        next_quiz()
        return

    lbl_timer.config(text=f"残り {remain} 秒")
    root.after(1000, update_timer)

# ----------------- 次の問題 -----------------
def next_quiz():
    global start_time, timer_running

    lbl_quiz.config(text=make_quiz())
    entry.delete(0, tk.END)
    entry.focus()

    start_time = time.time()
    timer_running = True
    update_timer()

# ----------------- 解答チェック -----------------
def check_answer(event=None):
    global timer_running
    if scene != "クイズ":
        return

    timer_running = False  # タイマー停止

    user = entry.get().upper()
    end = time.time()

    win = tk.Toplevel(root)
    win.title("結果")
    win.resizable(False, False)
    win.configure(bg="#222222")

    if user == answer:
        msg = f"正解！\n所要時間 {end - start_time:.2f} 秒"
        color = "lime"
    else:
        msg = f"不正解\n正解は {answer}"
        color = "red"

    tk.Label(win, text=msg, font=("Arial", 18, "bold"), fg=color, bg="#222222")\
        .pack(padx=30, pady=20)

    tk.Button(
        win, text="次の問題へ",
        font=("Arial", 16, "bold"),
        width=20, height=2,
        bg="#555555", fg="white",
        activebackground="#777777", activeforeground="white",
        command=lambda: [win.destroy(), next_quiz()]
    ).pack(pady=10)

# ----------------- タイトルへ戻る -----------------
def back_title():
    global scene, timer_running
    timer_running = False
    scene = "タイトル"

    lbl_title.config(text="アルファベットクイズ")
    lbl_quiz.config(text="")
    lbl_timer.pack_forget()
    entry.pack_forget()
    quiz_btn_frame.pack_forget()

    # タイトルボタンとアルファベット表示を再表示
    alphabet_frame.pack(pady=10)
    title_frame.pack(expand=True)

# ----------------- UI -----------------
root = tk.Tk()
root.title("アルファベットクイズ")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg="#222222")  # 背景色

# タイトル表示
lbl_title = tk.Label(root, text="アルファベットクイズ",
                     font=("Arial", 26, "bold"), fg="white", bg="#222222")
lbl_title.pack(pady=20)

# ----------------- アルファベット表示（タイトル画面用） -----------------
alphabet_frame = tk.Frame(root, bg="#222222")
alphabet_frame.pack(pady=10)

lbl_hint = tk.Label(alphabet_frame, text="足りない文字ど～れだ？",
                    font=("Arial", 16, "bold"), fg="white", bg="#222222")
lbl_hint.pack()

letters_frame = tk.Frame(alphabet_frame, bg="#222222")
letters_frame.pack(pady=5)

colors = ["#FF4B4B", "#FFB74B", "#FFD54B", "#4CAF50", "#4DD0E1", "#2196F3", "#BA68C8"]
for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
    lbl = tk.Label(letters_frame, text=c, font=("Arial", 18, "bold"),
                   fg=colors[i % len(colors)], bg="#222222")
    lbl.pack(side="left", padx=3)

# ----------------- タイトルボタン用フレーム（中央に配置） -----------------
title_frame = tk.Frame(root, bg="#222222")
title_frame.pack(expand=True)

btn_style = {"font":("Arial",16,"bold"), "width":20, "height":2,
             "bg":"#555555", "fg":"white", "activebackground":"#777777",
             "activeforeground":"white"}

btn_start = tk.Button(title_frame, text="スタート", **btn_style, command=start_game)
btn_start.pack(pady=10)

btn_answer = tk.Button(title_frame, text="解答（Enter）", **btn_style, command=check_answer)
btn_answer.pack(pady=10)

btn_back = tk.Button(title_frame, text="タイトルへ戻る", **btn_style, command=back_title)
btn_back.pack(pady=10)

# ----------------- クイズ表示 -----------------
lbl_quiz = tk.Label(root, text="", font=("Courier", 22, "bold"), fg="white", bg="#222222")
lbl_quiz.pack(pady=10)

# 入力欄（最初は非表示）
entry = tk.Entry(root, font=("Arial", 20, "bold"), width=6, justify="center", bg="#333333", fg="white", insertbackground="white")
entry.bind("<Return>", check_answer)

# タイマー表示（クイズ中のみ）
lbl_timer = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="lime", bg="#222222")

# ----------------- クイズ中用ボタンフレーム（縦並び） -----------------
quiz_btn_frame = tk.Frame(root, bg="#222222")
btn_quiz_answer = tk.Button(
    quiz_btn_frame, text="解答（Enter）",
    font=("Arial", 16, "bold"), width=25, height=3,
    bg="#555555", fg="white", activebackground="#777777", activeforeground="white",
    command=check_answer
)
btn_quiz_answer.pack(pady=10)

btn_quiz_back = tk.Button(
    quiz_btn_frame, text="タイトルへ戻る",
    font=("Arial", 16, "bold"), width=25, height=3,
    bg="#555555", fg="white", activebackground="#777777", activeforeground="white",
    command=back_title
)
btn_quiz_back.pack(pady=10)

root.mainloop()
