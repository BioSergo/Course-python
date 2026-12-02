#!/usr/bin/env python3



from collections import Counter
from .lyrics import Lyrics, clean_word


def get_last_word(line):
    """
    Извлекает последнее очищенное слово из строки.

    :param line: Строка текста песни.
    :return: Последнее слово в нижнем регистре без знаков препинания.
    """
    words = line.split()
    if not words:
        return ""
    return clean_word(words[-1])


class RhymeAnalyzer(Lyrics):
    """
    Класс для поиска рифм и повторяющихся строк (наследуется от Lyrics).

    :param text: Исходный текст песни.
    :param suffix_len: Количество последних букв слова для сравнения рифмы.
    """

    def __init__(self, text: str = "", suffix_len: int = 3):
        """
        Инициализирует анализатор рифм и повторов.

        :param text: Исходный текст песни.
        :param suffix_len: Длина окончания слова для поиска рифмы (по умолчанию 3).
        """
        super().__init__(text)
        self._suffix_len = 0
        self._suffix_len = suffix_len

    def find_repeated_lines(self):
        """
        Находит строки, которые повторяются в песне более одного раза.

        :return: Словарь, где ключ — строка в нижнем регистре, а значение — число повторов.
        """
        if not self._lines:
            self.split_lines()
        normalized_lines = [line.lower() for line in self._lines]
        counts = Counter(normalized_lines)
        return {line: count for line, count in counts.items() if count > 1}

    def find_rhymes(self) -> list[tuple[str, str]]:
        """
        Находит пары соседних или близких строк с совпадающими окончаниями слов.

        :return: Список кортежей из двух рифмующихся строк.
        """
        if not self._lines:
            self.split_lines()

        rhymes = []
        endings = []

        for line in self._lines:
            last_word = get_last_word(line)
            ending = last_word[-self._suffix_len:] if len(last_word) >= self._suffix_len else last_word
            endings.append((line, last_word, ending))

        for i in range(len(endings)):
            for j in range(i + 1, min(i + 3, len(endings))):
                line1, word1, end1 = endings[i]
                line2, word2, end2 = endings[j]

                if end1 and end1 == end2 and word1 != word2:
                    rhymes.append((line1, line2))

        return rhymes


if __name__ == "__main__":
    pass



