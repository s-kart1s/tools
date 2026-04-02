# wav-trimmer

WAVファイルの前後の無音部分を自動検出してトリミングするツールです。

## 必要環境

- Python 3.x
- ffmpeg

### ffmpegのインストール

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg
```

### Pythonライブラリのインストール

```bash
pip3 install -r requirements.txt
# または
python3 -m pip install -r requirements.txt
```

## 使い方

```bash
python3 trim_wav.py [input] [output] [オプション]
```

### 引数

| 引数 | 説明 | デフォルト |
|------|------|-----------|
| `input` | 入力フォルダのパス | `./input` |
| `output` | 出力フォルダのパス | `./output` |

### オプション

| オプション | 説明 | デフォルト |
|-----------|------|-----------|
| `--threshold` | 無音とみなすdBFSの閾値 | `-40.0` |
| `--min-silence` | 最小無音時間(ms) | `500` |

## 使用例

```bash
# デフォルト設定で実行（./input → ./output）
python3 trim_wav.py

# フォルダを指定して実行
python3 trim_wav.py /path/to/input /path/to/output

# 無音閾値を変更して実行（より厳しく検出）
python3 trim_wav.py --threshold -50

# すべてのオプションを指定
python3 trim_wav.py ./input ./output --threshold -35 --min-silence 300
```

## 動作仕様

- 指定フォルダ内のWAVファイルを再帰的に検索して処理
- 前後の無音部分を自動検出してトリミング
- 元ファイルは上書きせず、outputフォルダに同じファイル名で保存
- サブフォルダ構造はそのまま維持
- 処理の進捗と完了ファイル数をターミナルに表示
