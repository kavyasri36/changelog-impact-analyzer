from changelog_impact_analyzer.models import Chunk


class ChunkNotFoundError(Exception):
    """Exception raised when a chunk is not found."""
    
def find_chunk(chunk_id : str, store : dict[str, Chunk]) -> Chunk | None:
    return store.get(chunk_id, None)

def get_chunk_text(chunk_id : str, store : dict[str, Chunk]) -> str:
    chunk = find_chunk(chunk_id, store)
    if chunk is None:
        raise ChunkNotFoundError(f"Chunk with ID '{chunk_id}' not found.")
    return chunk.text
    
    