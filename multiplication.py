# 印出九九乘法表（只印下半三角形）

for i in range(1, 10):          # i 從 1 到 9
    for j in range(1, i + 1):   # j 從 1 到 i
        print(f"{j}x{i}={i*j}", end="\t")
    print()                     # 每列結束後換行