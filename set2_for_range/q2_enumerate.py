"""
tasks = ["バックアップ取得", "パッチ適用", "動作確認"]

enumerate を使って、次のように表示してください。
1. バックアップ取得
2. パッチ適用
3. 動作確認
"""

tasks = ["バックアップ取得", "パッチ適用", "動作確認"]

for i, task in enumerate(tasks, start=1):
    print(str(i)+".",task)
    print(f"{i}. {task}")