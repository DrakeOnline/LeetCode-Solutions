import pytest
from solution import Solution

@pytest.mark.parametrize(
    "word, expected",
    [
        ("USA", True),
        ("leetcode", True),
        ("Google", True),
        ("FlaG", False),
        ("aB", False),
        ("A", True),
        ("a", True),
        ("FFFFFFFFFFFFFFFFFFFFf", False)
    ],
)
def test_detect_capital_use(word, expected):
    """Evaluates various string patterns to ensure correctness of the capital detection logic."""
    sol = Solution()
    assert sol.detectCapitalUse(word) == expected