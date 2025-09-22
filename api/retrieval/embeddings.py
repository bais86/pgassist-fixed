from typing import List
from ..config import settings

def embed_texts(chunks: List[str]) -> List[list[float]]:
    dim = settings.EMBED_DIM
    return [[0.0]*dim for _ in chunks]
