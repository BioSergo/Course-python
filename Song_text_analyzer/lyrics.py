#!/usr/bin/env python3

import re


def clean_word(word: str) -> str:
    """Очищает слово от знаков препинания и переводит в нижний регистр.

    :param word: Исходное слово из текста.
    :return: Очищенное слово в нижнем регистре.
    """
    return re.sub(r"[^\w\s-]", "", word).lower()

class Lyrics:
    """Базовый класс для хранения и первичной обработки текста песни.

        :param text: Исходный текст песни (по умолчанию пустая строка).
        """

    def __init__(self, text: str = ""):
        """Инициализирует объект текста песни.

        :param text: Исходный текст песни.
        """
        self._text = text
        self._lines = []
        self._words = []

    def load_from_file(self, filepath: str, encoding: str = "utf-8"):
        """
        Загружает текст песни из текстового файла.

        :param filepath: Путь к файлу с текстом песни.
        :param encoding: Кодировка файла (по умолчанию 'utf-8').
        """
        with open(filepath, "r", encoding=encoding) as file:
            self._text = file.read()

    def split_lines(self) -> list[str]:
        """
        Разбивает текст на строки и сохраняет в атрибут.

        :return: Список очищенных от крайних пробелов непустых строк.
        """
        self._lines = [line.strip() for line in self._text.splitlines() if line.strip()]
        return self._lines

    def extract_words(self) -> list[str]:
        """
        Извлекает очищенные слова из текста и сохраняет в атрибут.

        :return: Список слов в нижнем регистре без знаков препинания.
        """
        raw_words = self._text.split()
        self._words = [clean_word(w) for w in raw_words if clean_word(w)]
        return self._words

    def get_text(self) -> str:
        """
        Возвращает исходный текст песни.

        :return: Исходный текст песни.
        """
        return self._text

    def get_lines(self) -> list[str]:
        """
        Возвращает список строк песни.

        :return: Список строк песни.
        """
        return self._lines

    def get_words(self) -> list[str]:
        """
        Возвращает список слов песни.

        :return: Список слов песни.
        """
        return self._words


if __name__ == "__main__":
    pass






