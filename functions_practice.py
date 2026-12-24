def celsius_to_fahrenheit(c):
    """攝氏轉華氏"""
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    """華氏轉攝氏"""
    return (f - 32) * 5 / 9


def print_table(n):
    """印出 n 的乘法表（1 到 9）"""
    for i in range(1, 10):
        print(f"{n} x {i} = {n * i}")

def main():
    print("25°C =", celsius_to_fahrenheit(25), "°F")
    print("77°F =", round(fahrenheit_to_celsius(77), 2), "°C")
    print_table(7)


if __name__ == "__main__":
    main()
# 測試這三個函式
print("25°C =", celsius_to_fahrenheit(25), "°F")
print("77°F =", round(fahrenheit_to_celsius(77), 2), "°C")
print_table(7)