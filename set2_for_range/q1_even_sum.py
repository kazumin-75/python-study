"""
range のステップを使って、1〜100の偶数の合計を計算してください
"""
# total = 0
# for i in range(1,101):
#     if i % 2 == 0:
#         total += i
#
# print(total)

"""
review
問題文の「range のステップを使って」がまだできていません。
今の書き方は、1〜100 を全部回して、if で奇数をとばしています。

ヒント
偶数だけを最初から取り出す range は書けないでしょうか？ 
最初の偶数はいくつでしょうか？ 
"""

total = 0
# print(list(range(2, 101, 2)))

for i in range(2, 101, 2):
    total += i
print(total)


"""
おまけ
sum function 使うと一行でかけるよ
"""
print(sum(range(2, 101, 2)))