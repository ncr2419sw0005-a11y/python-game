import random
import time
#問題文
data = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

#問題文と答えに分ける
x = random.randint(0, 25)
#問題から答えを削除する
answer = data.pop(x)
#問題をシャッフルする
#random.shuffle(data)
shuffled = []
while len(data) > 0:
    #乱数を生成
    i = random.randint(0, len(data) - 1)
    #乱数に該当する文字を調べる
    char = data[i]
    #dataからpop()で抜き取る
    data.pop(i)
    #shuffledにappend()する
    shuffled.append(char)
    
#大文字と小文字を混ぜる
mixed = []
for d in shuffled:
    flg = random.randint(0,1)
    if flg:
        mixed.append(d.lower())
    else:
        mixed.append(d)
        
print("欠けている文字を当ててください")
print("".join(mixed))

#時間の計測
start = time.time()

while True:
    #解答の取得
    input_letter = input("欠けている文字は何ですか？>>")
    if answer == input_letter.upper():
        #時間の取得
        end = time.time()
        print(f"正解です　所要時間は{end - start}秒です")
        break
    print("違います")


print("終了しました")