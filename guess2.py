import random

score = 5
while True:
    r = random.randint(1,10)
    for i in range(1,11):
        guess = int(input("数字を入力してください:"))
        if guess == 0:
            break
        if guess < r:
            print("もっと大きいです")
            score -= 1
        if guess > r:
            print("もっと小さいです")
            score -= 1
        if guess == r:
            print("正解です!")
            score += 10
            break
    if guess == 0:
        break

print(f"結果: {score}点")
print("終了")
