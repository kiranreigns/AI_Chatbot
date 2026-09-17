from abc import ABC, abstractmethod
from typing import List, Dict
import os
from openai import OpenAI
from anthropic import Anthropic


class AIProvider(ABC):
    @abstractmethod
    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.7, max_tokens: int = 300) -> str:
        pass


class OpenAIProvider(AIProvider):
    def __init__(self, api_key: str, model: str = "gpt-3.5-turbo"):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.7, max_tokens: int = 300) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content


class AnthropicProvider(AIProvider):
    def __init__(self, api_key: str, model: str = "claude-3-5-sonnet-20241022"):
        self.client = Anthropic(api_key=api_key)
        self.model = model

    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.7, max_tokens: int = 300) -> str:
        system_message = next((msg["content"] for msg in messages if msg["role"] == "system"), None)
        conversation = [msg for msg in messages if msg["role"] != "system"]
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system_message,
            messages=conversation,
        )
        return response.content[0].text


class A4FProvider(AIProvider):
    def __init__(self, api_key: str, model: str = "provider-6/gpt-oss-20b"):
        self.client = OpenAI(base_url="https://api.a4f.co/v1", api_key=api_key)
        self.model = model

    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.7, max_tokens: int = 300) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content


class ProviderFactory:
    @staticmethod
    def create_provider(provider_type: str) -> AIProvider:
        provider_type = provider_type.lower()
        
        if provider_type == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment")
            return OpenAIProvider(api_key, model)
        
        elif provider_type == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            model = os.getenv("ANTHROPIC_MODEL", "claude-3-5-sonnet-20241022")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY not found in environment")
            return AnthropicProvider(api_key, model)
        
        elif provider_type == "a4f":
            api_key = os.getenv("A4F_API_KEY")
            model = os.getenv("A4F_MODEL", "provider-6/gpt-oss-20b")
            if not api_key:
                raise ValueError("A4F_API_KEY not found in environment")
            return A4FProvider(api_key, model)
        
        else:
            raise ValueError(f"Unknown provider: {provider_type}")
