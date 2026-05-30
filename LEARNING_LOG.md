# LEARNING_LOG / 学習記録

**プロジェクト名：** weight_tracker  
**期間：** 2026年5月27日  
**目的：** Pythonの基礎学習（型ヒント・関数定義・リスト操作・数値計算・単体テスト）

---

## 自分で実装した部分 / What I implemented myself

### main.py

- メニュー表示・ループ制御（`while True` + `break`）の設計
- 全関数の役割を自分で考えて定義（`display_main_menu`, `record_weight`, `display_recorded_weights`, `display_weight_calculation_result`）
- `try / except ValueError` を使った `float()` 変換とバリデーション
- `enumerate` を使った番号付き一覧表示（`for index, weight in enumerate(...)`）
- `sum` / `max` / `min` / `round` を使った統計計算
- 0件チェック（`if len(recorded_weights) == 0`）によるゼロ除算対策
- 型ヒントの追加（`-> None`, `-> str`, `list[float]`, `tuple[float, float, float]`）
- `calculate_weight_calculation_result` を引数付きの純粋関数として切り出し
- メニューの区切り線や `(kg)` 表示などのUI改善
- `if __name__ == "__main__":` の記述

### tests/test_main.py

- `tests/` フォルダと `__init__.py` の作成（import エラーを自分で調査して解決）
- 正常系テスト（複数件のリスト）
- 境界値テスト（1件のリスト）
- 異常系テスト（空リストで `ZeroDivisionError` が発生することを確認）
- テスト実行後に期待値が間違っていることに気づき、`round` の結果を計算して修正

---

## AIに頼った部分 / What I relied on AI for

- 仕様の不明確な点の洗い出し（入力バリデーション・表示フォーマット・終了方法・メニュー設計）
- 各修正ポイントのヒント提示
  - `//` → `#` のコメント記法の指摘
  - `enumerate` の正しい使い方の方向性
  - `isdigit()` では小数に対応できない点の指摘
  - 文字列のまま `append` していた点の指摘
  - `float()` の二重変換が不要な点の指摘
  - `-> None` と `-> list[float]` の不整合の指摘
  - テスタビリティの観点からグローバル変数参照を引数に変える提案
- `pytest.raises` の書き方の提示
- 理想的なフォルダ構成の説明
- `requirements.txt` の書き方（直接依存のみ vs 全依存固定）の解説
- README.md の修正・整備

---

## 学習したこと / What I learned

### Pythonの基本構文

| 学習項目 | 内容 |
|---|---|
| コメント | `#` を使う（`//` はJavaScript/Java） |
| 関数定義 | `def 関数名():` （Javaの `static void` に相当） |
| 命名規則 | スネークケース（`record_weight`）← Javaのキャメルケースとの違い |
| 複数戻り値 | `return a, b, c` でタプルとして返せる |
| 文字列フォーマット | f-string（`f"{変数}"`） |

### 型ヒント

```python
def calculate_weight_calculation_result(weights: list[float]) -> tuple[float, float, float]:
```

- 引数と戻り値に型を明示できる
- JavaのGenerics（`List<Float>`）に近い感覚
- 実行時に強制はされないが、可読性・IDEサポートが向上する

### リスト操作

```python
recorded_weights.append(weight)          # 末尾に追加
for index, weight in enumerate(weights): # インデックス付きループ
```

### 例外処理

```python
try:
    weight = float(weight)
except ValueError:
    print("Invalid weight")
    return
```

- Javaの `try-catch` と同じ構造
- `float()` に変換できない文字列は `ValueError` を投げる

### テスタビリティ

- `input()` や `print()` を含む関数はテストが書きにくい
- 計算ロジックを**引数を受け取り値を返す純粋関数**として切り出すことでテストが書きやすくなる
- これは「責務の分離」と呼ばれる実務でも重要な考え方

### 単体テスト（pytest）

```python
def test_関数名():
    assert 実際の値 == 期待値

def test_例外ケース():
    with pytest.raises(ZeroDivisionError):
        関数()
```

- Javaの `JUnit` に対応するのがPythonの `pytest`
- テストが失敗することで「期待値の間違い」か「実装の間違い」かを発見できる
- 正常系・境界値・異常系の3パターンをカバーするのが基本

### プロジェクト構成

- `tests/` フォルダに `__init__.py` を置くことでpytestのimportが解決される
- `requirements.txt` には直接依存のみ書く方法と全依存を固定する方法がある
- 再現性を重視するプロジェクトでは全依存を記載する

---

## 振り返り / Reflection

最初に `//` コメントを書いてしまったり、`isdigit()` で小数対応ができていなかったりと、JavaやJavaScriptの癖が出た場面があった。しかし指摘を受けてすぐに修正でき、理由も理解できた。

テストについては「テストが落ちる → 期待値を自分で計算して修正する」という実務と同じサイクルを体験できたのが大きな収穫。

責務の分離（計算ロジックを純粋関数として切り出す）の重要性を、小さなプロジェクトを通じて実感できた。
