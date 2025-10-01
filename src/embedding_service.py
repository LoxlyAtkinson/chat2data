"""
Embedding Service for Query History and Semantic Search

Supports multiple embedding backends:
1. OpenAI Embeddings (if API key available)
2. Ollama Embeddings (local, free)
3. Simple TF-IDF fallback (no external dependencies)
"""

import numpy as np
from typing import List, Optional, Dict, Any
import hashlib
import pickle
from pathlib import Path


class EmbeddingService:
    """Abstract base for embedding services"""

    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for text"""
        raise NotImplementedError

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        return [self.embed_text(text) for text in texts]

    def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """Calculate cosine similarity between embeddings"""
        vec1 = np.array(embedding1)
        vec2 = np.array(embedding2)

        norm1 = np.linalg.norm(vec1)
        norm2 = np.linalg.norm(vec2)

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return float(np.dot(vec1, vec2) / (norm1 * norm2))


class SimpleEmbeddingService(EmbeddingService):
    """
    Simple TF-IDF based embedding service

    Fast, no external dependencies, works offline
    Good for basic semantic similarity
    """

    def __init__(self, cache_dir: str = "./data/embeddings"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

        # Simple vocabulary for SQL queries
        self.vocabulary = self._build_vocabulary()
        self.vocab_size = len(self.vocabulary)

    def _build_vocabulary(self) -> Dict[str, int]:
        """Build vocabulary for SQL domain"""
        # Common SQL keywords and terms
        sql_terms = [
            # SQL Keywords
            'select', 'from', 'where', 'join', 'inner', 'left', 'right', 'outer',
            'group', 'by', 'order', 'having', 'limit', 'offset', 'distinct',
            'count', 'sum', 'avg', 'min', 'max', 'as', 'on', 'and', 'or', 'not',
            'in', 'like', 'between', 'is', 'null', 'case', 'when', 'then', 'else',
            'insert', 'update', 'delete', 'create', 'table', 'index', 'view',

            # Common business terms
            'customer', 'order', 'product', 'price', 'quantity', 'date', 'name',
            'total', 'amount', 'status', 'type', 'category', 'description',
            'id', 'code', 'number', 'value', 'time', 'user', 'item',

            # Question words
            'how', 'many', 'what', 'which', 'who', 'when', 'where', 'show',
            'list', 'find', 'get', 'all', 'top', 'recent', 'latest', 'first',
            'last', 'average', 'total', 'maximum', 'minimum'
        ]

        return {term: idx for idx, term in enumerate(sql_terms)}

    def _tokenize(self, text: str) -> List[str]:
        """Simple tokenization"""
        # Convert to lowercase
        text = text.lower()

        # Remove special characters but keep spaces
        text = ''.join(c if c.isalnum() or c.isspace() else ' ' for c in text)

        # Split and filter
        tokens = [t for t in text.split() if len(t) > 2]

        return tokens

    def embed_text(self, text: str) -> List[float]:
        """
        Generate simple TF-IDF-like embedding

        Returns fixed-size vector based on vocabulary
        """
        tokens = self._tokenize(text)

        # Count term frequencies
        tf = {}
        for token in tokens:
            tf[token] = tf.get(token, 0) + 1

        # Normalize by document length
        total_terms = len(tokens) if tokens else 1

        # Create embedding vector with fixed size (vocab + 10 OOV buckets)
        final_size = self.vocab_size + 10
        embedding = [0.0] * final_size

        # Fill in vocabulary terms
        for term, freq in tf.items():
            if term in self.vocabulary:
                idx = self.vocabulary[term]
                # Simple TF (could enhance with IDF)
                embedding[idx] = freq / total_terms

        # Add hash-based features for OOV terms (out of vocabulary)
        oov_terms = [t for t in set(tokens) if t not in self.vocabulary]
        for term in oov_terms:
            # Hash to bucket (offset by vocab_size)
            bucket = (hash(term) % 10) + self.vocab_size
            embedding[bucket] += 1.0 / total_terms

        return embedding


class OllamaEmbeddingService(EmbeddingService):
    """
    Ollama-based embedding service

    Uses local Ollama models for embeddings
    Free, private, works offline
    """

    def __init__(self, model: str = "nomic-embed-text", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url
        self._check_availability()

    def _check_availability(self) -> bool:
        """Check if Ollama is available"""
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False

    def embed_text(self, text: str) -> List[float]:
        """Generate embedding using Ollama"""
        try:
            import requests

            response = requests.post(
                f"{self.base_url}/api/embeddings",
                json={
                    "model": self.model,
                    "prompt": text
                },
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                return data.get('embedding', [])
            else:
                raise Exception(f"Ollama API error: {response.status_code}")

        except Exception as e:
            # Fallback to simple embeddings
            print(f"Ollama embedding failed: {e}, using simple embeddings")
            fallback = SimpleEmbeddingService()
            return fallback.embed_text(text)


class OpenAIEmbeddingService(EmbeddingService):
    """
    OpenAI-based embedding service

    High quality embeddings
    Requires API key and internet
    """

    def __init__(self, api_key: str, model: str = "text-embedding-ada-002"):
        self.api_key = api_key
        self.model = model

    def embed_text(self, text: str) -> List[float]:
        """Generate embedding using OpenAI"""
        try:
            import openai

            openai.api_key = self.api_key

            response = openai.embeddings.create(
                model=self.model,
                input=text
            )

            return response.data[0].embedding

        except Exception as e:
            # Fallback to simple embeddings
            print(f"OpenAI embedding failed: {e}, using simple embeddings")
            fallback = SimpleEmbeddingService()
            return fallback.embed_text(text)


def get_embedding_service(
    provider: str = "simple",
    api_key: Optional[str] = None,
    ollama_host: Optional[str] = None
) -> EmbeddingService:
    """
    Factory function to get embedding service

    Args:
        provider: "simple", "ollama", or "openai"
        api_key: OpenAI API key (if using OpenAI)
        ollama_host: Ollama server URL (if using Ollama)

    Returns:
        EmbeddingService instance
    """
    if provider == "openai" and api_key:
        return OpenAIEmbeddingService(api_key)
    elif provider == "ollama":
        host = ollama_host or "http://localhost:11434"
        return OllamaEmbeddingService(base_url=host)
    else:
        # Default to simple
        return SimpleEmbeddingService()


# Convenience function
def embed_query(query: str, provider: str = "simple", **kwargs) -> List[float]:
    """
    Quick function to embed a query

    Args:
        query: Text to embed
        provider: Embedding provider
        **kwargs: Additional args for provider

    Returns:
        Embedding vector
    """
    service = get_embedding_service(provider, **kwargs)
    return service.embed_text(query)
