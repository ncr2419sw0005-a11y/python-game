import random
import time
import sys

# ===== 初期設定 =====
TIME_LIMIT = 30          # 制限時間（秒）
LOCK_TIME = 3            # 不正解時の入力禁止時間
LIE_RATE = 0.3           # 正解を嘘にする確率

data = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

x = random.randint(0, 25)
answer = data.pop(x)

def mix_case_and_shuffle(lst):
    random.shuffle(lst)
    return "".join(
        c.lower() if random.randint(0, 1) else c
        for c in lst
    )

print("💀💀💀 欠けている文字を当ててください 💀💀💀")
print("※制限時間あり / 正解しても信用されません")
print()

start = time.time()
miss = 0

print(mix_case_and_shuffle(data))

while True:
    now = time.time()

    # ⏳ 時間切れ
    if now - start > TIME_LIMIT:
        print("\n⏰ 時間切れです。あなたの負け。")
        print(f"正解は「{answer}」でした（遅すぎ）")
        sys.exit()

    try:
        input_letter = input("\n欠けている文字は？>> ")
    except KeyboardInterrupt:
        print("\n逃げるな💢")
        continue

    # ⌨ 入力チェック地獄
    if len(input_letter) != 1 or not input_letter.isalpha():
        print("💢 1文字のアルファベットって言ってるだろ")
        continue

    # ❌ 正誤判定
    if input_letter != answer:
        miss += 1
        print("❌ 違います")

        # ⌨ 入力禁止タイム
        print(f"⌛ {LOCK_TIME}秒間考え直してください…")
        time.sleep(LOCK_TIME)

        # 🔤 表示を毎回変える
        print("\n💢 問題を作り直しました")
        print(mix_case_and_shuffle(data))

        # 🤥 嘘ヒント
        if miss % 2 == 0:
            fake = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
            print(f"💡 ヒント：たぶん「{fake}」")

        continue

    # 😈 正解しても信用しない
    if random.random() < LIE_RATE:
        print("……")
        time.sleep(2)
        print("❌ それは違います（気のせい）")
        print("💢 やり直しです")
        print(mix_case_and_shuffle(data))
        continue

    # 🎉 やっと本当の正解
    end = time.time()
    print("\n🎉 正解です（今回は本当）")
    print(f"⌛ 所要時間：{end - start:.2f} 秒")
    print(f"💢 間違えた回数：{miss}")
    break

print("\n😇 終了しました。よく耐えましたね。")
