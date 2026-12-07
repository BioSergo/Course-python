#!/usr/bin/env python3
"""Консольный интерфейс (CLI) для демонстрации работы пакета."""

import argparse
from .lyrics import Lyrics
from .stats import Stats
from .rhyme import RhymeAnalyzer

EMPTY_STR = ""
INTERRUPTED_ERROR = 2
BASE_SUFFIX_NUM = 3
STANDARD_DELIMITED = ', '

def main(filepath, suffix):
    """Главная функция анализа текста песни.

    :param filepath: Путь к .txt файлу с текстом песни.
    :param suffix: Количество последних букв для поиска рифмы (по умолчанию 3).
    """
    song = Lyrics(EMPTY_STR)
    if filepath:
        print(f"Загружаем текст из файла: {filepath}\n")
        try:
            song.load_from_file(filepath)
        except (FileNotFoundError, UnicodeDecodeError, OSError) as err:
            print(f"Ошибка: {err}")
            exit(INTERRUPTED_ERROR)

    song_text = song.text
    print("--- ТЕКСТ ПЕСНИ ---")
    print(song_text.strip())

    stats = Stats(song_text)
    stats.split_lines()
    stats.extract_words()

    print(f"\n1. Количество строк: {stats.count_lines()}")
    print(f"2. Всего слов: {stats.count_words()}")
    print(f"3. Уникальных слов: {stats.count_unique_words()}")

    palindromes = stats.find_palindromes()
    if palindromes:
        print(f"\n5. Палиндромы: {STANDARD_DELIMITED.join(palindromes)}")
    else:
        print('\n5. Палиндромы не найдены')

    try:
        rhyme_analyzer = RhymeAnalyzer(song_text, suffix)
    except ValueError as err:
        print(f"Ошибка параметра: {err}")
        exit(INTERRUPTED_ERROR)

    rhyme_analyzer.split_lines()

    repeats = rhyme_analyzer.find_repeated_lines()
    print("\n6. Повторяющиеся строки:")
    if repeats:
        for line, count in repeats.items():
            print(f"- '{line}' (повторяется {count} раз)")
    else:
        print("- повторов не найдено")

    rhymes = rhyme_analyzer.find_rhymes()
    print(f"\n7. Найденные рифмы по {rhyme_analyzer.suffix_len} последним буквам:")
    if rhymes:
        for pair in rhymes:
            print(f"-'{pair['line1']}'  '{pair['line2']}'")
    else:
        print("- рифмы не найдены")

def parser_cli():
    """Разбирает аргументы командной строки и запускает анализ текста песни."""

    parser = argparse.ArgumentParser(prog="Анализ песен",
                                     description="Анализ текста песен: статистика, палиндромы и рифмы."
                                     )
    parser.add_argument(
        "-f", "--file", type=str,
        help="Путь к .txt файлу с текстом песни")
    parser.add_argument(
        "-s", "--suffix", type=int, default=BASE_SUFFIX_NUM,
        help="Количество последних букв для поиска рифмы (по умолчанию 3)")
    args = parser.parse_args()

    main(args.file, args.suffix)

if __name__ == "__main__":
    pass



