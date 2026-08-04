
"""
gpt4o.py

OpenAI GPT-4o adapter for compression_framework.
"""

import os
from openai import OpenAI
from compression_framework.adapters.base import BaseGenerator


class GPT4oGenerator(BaseGenerator):

    def __init__(
        self,
        model_name: str = "gpt-4o",
        temperature: float = 0.2,
        max_tokens: int = 2500,
        api_key: str | None = None,
    ):

        self.model_name = model_name
        self.temperature = temperature
        self.max_tokens = max_tokens

        self.client = OpenAI(
            api_key=api_key or os.environ["OPENAI_API_KEY"]
        )

    def generate(
        self,
        prompt: str,
    ) -> str:

        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=self.temperature,
            max_tokens=self.max_tokens,
        )

        return response.choices[0].message.content.strip()
