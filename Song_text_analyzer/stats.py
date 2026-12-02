#!/usr/bin/env python3

from collections import Counter
from .lyrics import Lyrics


def is_palindrome(word):
    """
    Проверяет, является ли слово палиндромом (длиной от 3 символов).

    :param word: Слово для проверки.
    :return: True, если слово читается одинаково в обоих направлениях, иначе False.
    """
    if len(word) < 3:
        return False
    return word == word[::-1]


class Stats(Lyrics):
    """
    Класс для анализа текста песни.
    """

    def count_lines(self):
        """
        Подсчитывает количество непустых строк в песне.

        :return: Количество строк.
        """
        if not self._lines:
            self.split_lines()
        return len(self._lines)

    def count_words(self) -> int:
        """
        Подсчитывает общее количество слов в песне.

        :return: Общее количество слов.
        """
        if not self._words:
            self.extract_words()
        return len(self._words)

    def count_unique_words(self) -> int:
        """
        Подсчитывает количество уникальных слов в песне.

        :return: Количество неповторяющихся слов.
        """
        if not self._words:
            self.extract_words()
        return len(set(self._words))

    def get_most_common_words(self, top_n: int = 5) -> list[tuple[str, int]]:
        """
        Находит наиболее часто встречающиеся слова в тексте.

        :param top_n: Количество самых частых слов для вывода (по умолчанию 5).
        :return: Список кортежей вида (слово, количество_вхождений).
        """
        if not self._words:
            self.extract_words()
        counter = Counter(self._words)
        return counter.most_common(top_n)

    def find_palindromes(self) -> list[str]:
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



