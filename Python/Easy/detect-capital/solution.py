from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Type


T = TypeVar("T")

class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        processor = WordProcessor()

        return processor.detect_capital_use(word)

# --- ABC Interface ---
class WordState(ABC, Generic[T]):
    @abstractmethod
    def handle(self, context: T, is_upper: bool) -> None:
        """Eavluate the character and transition state."""
        pass

    def transition(self, context: T, next_state: Type['WordState[T]']):
        context.set_state(next_state())
    
# --- Orchestrator ---
class WordProcessor:
    def __init__(self):
        self._state: WordState['WordProcessor'] = StartState()
        self.is_valid = True

    def set_state(self, state: WordState['WordProcessor']):
        self._state = state

        # Detects failstate because handle() isn't ran after last character
        if isinstance(state, FailState):
            self.is_valid = False

    def detect_capital_use(self, word: str) -> bool:
        for char in word:
            self._state.handle(self, char.isupper())

            # Short circuit for certainly invalid words
            if not self.is_valid:
                break

        return self.is_valid
    

# _____________________________Valid States_____________________________ 
# 1. Lemmatized:    All lowercase
# 2. Acronym:       All uppercase
# 3. Captialized:   1 uppercase followerd by all lowercases
# ______________________________________________________________________

# --- Concrete Classes ---
class StartState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        if is_upper:
            self.transition(context, GeneralUpperState)
        else:
            self.transition(context, LemmetizedState)

class GeneralUpperState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        if is_upper:
            self.transition(context, AcronymState)
        else:
            self.transition(context, CapitalizedState)

class LemmetizedState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        if is_upper:
            self.transition(context, FailState)

class CapitalizedState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        if is_upper:
            self.transition(context, FailState)

class AcronymState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        if not is_upper:
            self.transition(context, FailState)

class FailState(WordState[WordProcessor]):
    def handle(self, context: WordProcessor, is_upper: bool):
        # `is_valid` is not changed here
        # its changed in `set_state`
        pass