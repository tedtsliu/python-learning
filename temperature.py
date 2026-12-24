# 先問要哪一種轉換
mode = input("請輸入轉換模式（1: 攝氏轉華氏, 2: 華氏轉攝氏）：")

if mode == "1":
    celsius = float(input("請輸入攝氏溫度："))
    fahrenheit = celsius * 9 / 5 + 32
    print(f"{celsius}°C = {fahrenheit}°F")
elif mode == "2":
    fahrenheit = float(input("請輸入華氏溫度："))
    celsius = (fahrenheit - 32) * 5 / 9
    print(f"{fahrenheit}°F = {celsius:.2f}°C")
else:
    print("無效的選項，請輸入 1 或 2。")