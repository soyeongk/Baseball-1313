from typing import Any

from game_result import GameResult


class Game:
    def __init__(self):
        self._question = ""

    @property
    def question(self):
        raise AttributeError("읽을 수 없는 속성")

    @question.setter
    def question(self, value):
        self._question = value

    def get_strikes(self, guess_number):
        count = 0
        for i in range(3):
            if self._question[i] == guess_number[i]:
                count += 1
        return count

    def get_ball(self, guess_number):
        count = 0
        for i in range(3):
            if self._question[i] != guess_number[i]:
                if self._question.find(guess_number[i]) != -1:
                    count += 1
        return count

    def guess(self, guess_number) -> GameResult:
        self._assert_illegal_value(guess_number)
        if guess_number == self._question:
            return GameResult(True, 3, 0)
        return GameResult(False, self.get_strikes(guess_number), self.get_ball(guess_number))

    def _assert_illegal_value(self, guess_number):
        if guess_number is None:
            raise TypeError("입력이 None 입니다.")

        if not isinstance(guess_number, str) or len(guess_number) != 3:
            raise TypeError("입력은 3자리 문자열이어야 합니다.")

        if not guess_number.isdigit():
                raise TypeError("모든 문자는 숫자로 구성되어야 합니다.")

        if self._is_duplicated_number(guess_number):
            raise TypeError("중복된 숫자가 존재합니다.")

    def _is_duplicated_number(self, guess_number) -> Any:
        return len(set(guess_number)) != 3