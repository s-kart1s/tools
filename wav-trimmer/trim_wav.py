#!/usr/bin/env python3
"""WAVファイルの前後の無音部分を自動検出してトリミングするスクリプト。"""

import argparse
import os
import sys
from pathlib import Path

from pydub import AudioSegment
from pydub.silence import detect_leading_silence


def trim_silence(audio: AudioSegment, silence_thresh: float, min_silence_len: int) -> AudioSegment:
    """AudioSegmentの前後の無音部分をトリミングする。"""
    # 先頭の無音を検出
    start_trim = detect_leading_silence(audio, silence_threshold=silence_thresh, chunk_size=10)
    # 末尾の無音を検出（逆順にして先頭無音検出を利用）
    end_trim = detect_leading_silence(audio.reverse(), silence_threshold=silence_thresh, chunk_size=10)

    duration = len(audio)
    trimmed = audio[start_trim: duration - end_trim]
    return trimmed


def find_wav_files(folder: Path) -> list[Path]:
    """指定フォルダ以下のWAVファイルを再帰的に検索する。"""
    return list(folder.rglob("*.wav")) + list(folder.rglob("*.WAV"))


def process_file(input_path: Path, output_path: Path, silence_thresh: float, min_silence_len: int) -> None:
    """単一のWAVファイルをトリミングして保存する。"""
    audio = AudioSegment.from_wav(str(input_path))
    trimmed = trim_silence(audio, silence_thresh, min_silence_len)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    trimmed.export(str(output_path), format="wav")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="WAVファイルの前後の無音部分を自動検出してトリミングします。"
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="./input",
        help="入力フォルダのパス (デフォルト: ./input)",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="./output",
        help="出力フォルダのパス (デフォルト: ./output)",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=-40.0,
        help="無音とみなすdBFSの閾値 (デフォルト: -40.0)",
    )
    parser.add_argument(
        "--min-silence",
        type=int,
        default=500,
        help="最小無音時間(ms) (デフォルト: 500)",
    )
    args = parser.parse_args()

    input_folder = Path(args.input)
    output_folder = Path(args.output)

    if not input_folder.exists():
        print(f"エラー: 入力フォルダが見つかりません: {input_folder}", file=sys.stderr)
        sys.exit(1)

    output_folder.mkdir(parents=True, exist_ok=True)

    wav_files = find_wav_files(input_folder)
    if not wav_files:
        print(f"WAVファイルが見つかりませんでした: {input_folder}")
        sys.exit(0)

    total = len(wav_files)
    print(f"処理対象: {total} ファイル")
    print(f"無音閾値: {args.threshold} dBFS  最小無音時間: {args.min_silence} ms")
    print()

    success = 0
    for i, wav_path in enumerate(wav_files, start=1):
        relative = wav_path.relative_to(input_folder)
        out_path = output_folder / relative
        print(f"[{i}/{total}] {relative} ...", end=" ", flush=True)
        try:
            process_file(wav_path, out_path, args.threshold, args.min_silence)
            print("完了")
            success += 1
        except Exception as e:
            print(f"失敗 ({e})")

    print()
    print(f"完了: {success}/{total} ファイルを処理しました。")
    print(f"出力先: {output_folder.resolve()}")


if __name__ == "__main__":
    main()
