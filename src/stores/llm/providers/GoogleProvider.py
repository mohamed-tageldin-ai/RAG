from ..LLMInterface import LLMInterface
from google import genai
import logging
from ..LLMEnums import GoogleEnums

class GoogleProvider(LLMInterface):

    def __init__(self, api_key: str,
                       default_input_max_characters: int=1000,
                       default_generation_max_output_tokens: int=1000,
                       default_generation_temperature: float=0.1,
                       thinking_level: str="medium"):
        
        self.api_key = api_key

        self.default_input_max_characters = default_input_max_characters
        self.default_generation_max_output_tokens = default_generation_max_output_tokens
        self.default_generation_temperature = default_generation_temperature
        self.thinking_level = thinking_level

        self.generation_model_id = None

        self.embedding_model_id = None
        self.embedding_size = None

        self.client = genai.Client(
            api_key = self.api_key,
        )

        self.enums = GoogleEnums
        self.logger = logging.getLogger(__name__)

    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id

    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size

    def process_text(self, text: str):
        return text[:self.default_input_max_characters].strip()

    def generate_text(self, prompt: str, chat_history: str=None,
                            max_output_tokens: int=None, thinking_level: str=None):

        if not self.client:
            self.logger.error("Google client was not set")
            return None

        if not self.generation_model_id:
            self.logger.error("Generation model for Google was not set")
            return None

        system_instruction = chat_history
        if isinstance(chat_history, list):
            system_instruction = "\n".join(
                message["content"] for message in chat_history
                if message["role"] == self.enums.SYSTEM.value
            )

        response = self.client.interactions.create(
            model=self.generation_model_id,
            input=prompt,
            system_instruction=system_instruction or "",
            generation_config={
                "max_output_tokens": max_output_tokens or self.default_generation_max_output_tokens,
                "thinking_level": thinking_level,
            }
        )

        if not response or not response.output_text:
            self.logger.error("Error while generating text with Google")
            return None

        return response.output_text



    def embed_text(self, text: str, document_type: str=None):

        if not self.client:
            self.logger.error("Google client was not set")
            return None

        if not self.embedding_model_id:
            self.logger.error("Embedding model from Google was not set")
            return None

        response = self.client.embeddings.create(
            model = self.embedding_model_id,
            input = self.process_text(text),
        )

        if not response or not response.data or len(response.data) == 0 or not response.data[0].embedding:
            self.logger.error("Error while embedding text with Google")
            return None

        return response.data[0].embedding

    def construct_prompt(self, prompt: str, role: str):
        return{
            "role": role,
            "content": self.process_text(prompt)
        }
