"""
input で数字を1つ受け取ります。
素数なら「7 は素数です」、素数でなければ「8 は素数ではありません（2で割り切れる）」と表示します。
range と for else を使ってください。
"""

num = input(int)

for i in range(2, 5):
    if num % i == 0:
        break
else:
    print(f"{num} は素数です")

print(f"{num} は素数ではありません（{i}で割り切れる）")

