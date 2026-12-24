# 先問要哪一種轉換
from functions_practice import celsius_to_fahrenheit, fahrenheit_to_celsius
mode = input("請輸入轉換模式（1: 攝氏轉華氏, 2: 華氏轉攝氏）：")

if mode == "1":
    celsius = float(input("請輸入攝氏溫度："))
    fahrenheit = celsius_to_fahrenheit(celsius)
    print(f"{celsius}°C = {fahrenheit}°F")
elif mode == "2":
    fahrenheit = float(input("請輸入華氏溫度："))
    celsius = fahrenheit_to_celsius(fahrenheit)
    print(f"{fahrenheit}°F = {celsius:.2f}°C")
else:
    print("無效的選項，請輸入 1 或 2。")