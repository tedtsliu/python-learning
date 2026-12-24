import random

# 產生 1 到 100 的隨機整數
secret = random.randint(1, 100)

print("我想了一個 1 到 100 的數字，你來猜！")

# 用 while 迴圈讓玩家可以一直猜，直到猜中為止
attempts = 0
while attempts < 5:
    guess = int(input("請輸入你的猜測："))
    attempts += 1
    if attempts == 5:
        if guess == secret:
            print(f"恭喜！答案就是 {secret}。")
            break
        else:
            print(f"次數用完了，答案是 {secret}")
            break
    if guess < secret:
        print("太小了！再試一次。")
    elif guess > secret:
        print("太大了！再試一次。")
    else:
        print(f"恭喜！答案就是 {secret}。")
        break  # 猜中就跳出迴圈
    
    