from ..LLMInterface import LLMInterface
from ..LLMEnums import GoogleEnums
from ..LLMEnums import GoogleEnums, DocumentTypeEnum
from google import genai
from google.genai import types
import logging
from typing import List, Union, Optional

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



    def embed_text(
        self, text: Union[str, List[str]], document_type: str = None
    ) -> Optional[List[List[float]]]:
        if not self.client:
            self.logger.error("Google client was not set")
            return None

        if not self.embedding_model_id:
            self.logger.error("Embedding model for Google was not set")
            return None

        if isinstance(text, str):
            text = [text]

        task_type = "RETRIEVAL_DOCUMENT"
        if document_type == DocumentTypeEnum.QUERY.value:
            task_type = "RETRIEVAL_QUERY"

        response = self.client.models.embed_content(
            model=self.embedding_model_id,
            contents=[self.process_text(t) for t in text],
            config=types.EmbedContentConfig(
                task_type=task_type, output_dimensionality=self.embedding_size
            ),
        )

        if not response or not response.embeddings or not response.embeddings[0].values:
            self.logger.error("Error while embedding text with Google")
            return None

        return [item.values for item in response.embeddings]

    def construct_prompt(self, prompt: str, role: str):
        return{
            "role": role,
            "content": prompt
        }
