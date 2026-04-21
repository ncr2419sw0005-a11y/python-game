import random,time
#問題文
data = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
data = list(data)
# 問題文と答えに分ける
x = random.randint(0,25)
# 問題から答えを削除する
answer = data.pop(x)
# 問題をシャッフルする
# random.shuffle(data)
shuffled = []
while len(data) > 0:
    #乱数を生成
    x = random.randint(0,len(data)-1)
    #乱数に該当する文字を調べる
    x_val = data[x]
    # dataからpop()で抜き取る
    data.pop(x)
    #shuffledにappend()する
    shuffled.append(x_val)

# 大文字小文字を混ぜる
mixed = []
for d in shuffled:
    flg = random.randint(0,1)
    if flg:
        mixed.append(d.lower())
    else:
        mixed.append(d)
        
print(f"答え:{answer} 問題:{mixed}")

# ここからスタート
print("欠けている文字を当ててください")
for d in mixed:
    print(d,end="")
    
# 時間の計測
start = time.time()

while True:
    # 解答の取得
    input_letter = input("欠けている文字はなんですか？>>")
    # 照合
    if answer == input_letter.upper():
        # 時間の取得
        end = time.time()
        print(f"正解です 所要時間は{end - start}秒でした")
        break
    print("違います")
    
print("終了しました")