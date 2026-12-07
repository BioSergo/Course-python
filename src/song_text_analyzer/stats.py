#!/usr/bin/env python3

from .lyrics import Lyrics

MIN_PALINDROME_WORD_LENGTH = 3
REVERSE_NUMBER = -1

def is_palindrome(word):
    """
    Проверяет, является ли слово палиндромом (длиной от 3 символов).

    :param word: Слово для проверки.
    :return: True, если слово читается одинаково в обоих направлениях, иначе False.
    """
    if len(word) < MIN_PALINDROME_WORD_LENGTH:
        return False
    return word == word[::REVERSE_NUMBER]


class Stats(Lyrics):
    """
    Класс для анализа текста песни.
    """

    def count_lines(self) :
        """
        Подсчитывает количество непустых строк в песне.

        :return: Количество строк.
        """
        if not self._lines:
            self.split_lines()
        return len(self._lines)

    def count_words(self):
        """
        Подсчитывает общее количество слов в песне.

        :return: Общее количество слов.
        """
        if not self._words:
            self.extract_words()
        return len(self._words)

    def count_unique_words(self):
        """
        Подсчитывает количество уникальных слов в песне.

        :return: Количество неповторяющихся слов.
        """
        if not self._words:
            self.extract_words()
        return len(set(self._words))


    def find_palindromes(self):
        """
        Находит все уникальные слова-палиндромы в тексте песни.

        :return: Отсортированный список найденных слов-палиндромов.
        """
        if not self._words:
            self.extract_words()
        palindromes = set()
        for word in self._words:
            if is_palindrome(word):
                palindromes.add(word)
        return sorted(palindromes)

if __name__ == "__main__":
    pass



