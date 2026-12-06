#!/usr/bin/env python3

import re

PATTERN = r"[^\w\s-]"

def clean_word(word):
    """Очищает слово от знаков препинания и переводит в нижний регистр.

    :param word: Исходное слово из текста.
    :return: Очищенное слово в нижнем регистре.
    """
    return re.sub(PATTERN, "", word).lower()

class Lyrics:
    """
    Базовый класс для хранения и обработки текста песни.

    """
    def __init__(self, text):
        """Инициализирует объект текста песни.

        :param text: Исходный текст песни.
        """
        self._text = ""
        self._text = text
        self._lines = []
        self._words = []

    @property
    def text(self):
        """
        Возвращает исходный текст песни.

        :return: Исходный текст песни.
        """
        return self._text

    @text.setter
    def text(self, new_text):
        """
        Сеттер: устанавливает новый текст и сбрасывает старые строки и слова.

        :param new_text: Новый текст песни.
        """
        self._text = new_text
        self._lines = []
        self._words = []

    @property
    def lines(self):
        """
        Возвращает список строк песни.

        :return: Список строк песни.
        """
        return self._lines

    @property
    def words(self):
        """
        Возвращает список слов песни.

        :return: Список слов песни.
        """
        return self._words

    def load_from_file(self, filepath):
        """
        Загружает текст песни из текстового файла.

        :param filepath: Путь к файлу с текстом песни.
        """
        with open(filepath, "r", encoding="utf-8") as file:
            self.text = file.read()

    def split_lines(self):
        """
        Разбивает текст на строки и сохраняет в атрибут.

        :return: Список очищенных от крайних пробелов непустых строк.
        """
        self._lines = []
        split_lines = self._text.splitlines()
        for line in split_lines:
            raw_line = line.strip()
            if raw_line:
                self._lines.append(raw_line)

        return self._lines

    def extract_words(self):
        """
        Извлекает очищенные слова из текста и сохраняет в атрибут.

        :return: Список слов в нижнем регистре без знаков препинания.
        """
        raw_words = self._text.split()
        self._words = []
        for w in raw_words:
            word = clean_word(w)
            if word:
                self._words.append(word)

        return self._words

if __name__ == "__main__":
    pass






