# weight_tracker / 体重記録CLI

![Python](https://img.shields.io/badge/Python-3.12-blue)
![pytest](https://img.shields.io/badge/pytest-9.0.3-blue)
![License](https://img.shields.io/badge/License-ISC-blue)

Python で作ったシンプルな体重記録の CLI ツールです。  
This is a simple CLI tool for tracking weight, written in Python.

---

## 概要 / Overview

メニュー番号を入力して体重の記録・一覧表示・統計計算を行う CLI ツールです。  
型ヒント・関数定義・リスト操作・数値計算・単体テストを中心に実装しています。

A CLI tool that records weight, displays a list, and calculates statistics by entering menu numbers.  
It primarily implements type hints, function definitions, list manipulation, numerical calculations, and unit tests.

---

## 機能 / Features

| # | 機能 | Description |
|---|------|-------------|
| 1 | 体重の記録 | Record weight |
| 2 | 記録した体重の一覧表示 | Display recorded weights |
| 3 | 平均・最大・最小の表示 | Display average, max, and min weight |
| 4 | 終了 | Exit the tool |

---

## Tech Stack / 技術スタック

- **Python** 3.12
- **pytest** 9.0.3

---

## Project Structure / フォルダ構成

```
weight_tracker_py/
├── tests/
│   ├── __init__.py
│   └── test_main.py     # 単体テスト / Unit tests
├── main.py              # エントリーポイント / Entry point
├── requirements.txt     # 依存パッケージ一覧 / Dependencies
└── README.md
```

---

## Getting Started / セットアップ

### 必要環境 / Prerequisites

- Python 3.12

### 1. Clone the repository / リポジトリのクローン

```bash
git clone https://github.com/your-username/weight_tracker_py.git
cd weight_tracker_py
```

### 2. Create and activate virtual environment / 仮想環境の作成と有効化

```bash
python -m venv venv

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies / 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 4. Run the app / アプリの起動

```bash
python main.py
```

### 5. Run tests / テストの実行

```bash
pytest
```

---

## 実行例 / Example

```
--------------------------------
1. Record weight
2. Display the recorded weights
3. Display the weight calculation result
4. Exit
--------------------------------
Enter your choice: 1
Enter your weight(kg): 70.5
--------------------------------
Enter your choice: 3
Weight calculation result:
Average weight: 70.5
Max weight: 70.5
Min weight: 70.5
```

---

## Notes / 注意事項

- データは**メモリ上**に保存されるため、終了時に失われます。  
  Data is stored **in memory** and will be lost when the program exits.
