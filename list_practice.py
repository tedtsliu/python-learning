# 建立一個串列
fruits = ["蘋果", "香蕉", "橘子", "葡萄"]

# 走訪串列
print("水果清單：")
for fruit in fruits:
    print("-", fruit)

# 新增與刪除
fruits.append("西瓜")          # 加到最後面
fruits.insert(1, "草莓")       # 插入到索引 1 的位置
print("\n新增後：", fruits)

fruits.remove("香蕉")          # 移除指定項目
last = fruits.pop()            # 取出並移除最後一個
print("移除後：", fruits)
print("被 pop 出來的是：", last)

# 切片
print("\n前兩個：", fruits[:2])
print("倒數兩個：", fruits[-2:])

# 排序與長度
print("長度：", len(fruits))