
"""
base.py

Abstract interface for all generators.
"""

from abc import ABC, abstractmethod


class BaseGenerator(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
    ) -> str:
        pass
