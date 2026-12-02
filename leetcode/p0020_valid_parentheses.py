class Solution:
    def isValid(self, s: str) -> bool:
        closing_for = {"(": ")", "[": "]", "{": "}"}
        expected: list[str] = []
        for character in s:
            if character in closing_for:
                expected.append(closing_for[character])
            elif not expected or expected.pop() != character:
                return False
        return not expected
