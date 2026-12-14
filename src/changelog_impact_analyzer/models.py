from pydantic import BaseModel


class Chunk(BaseModel):
    """
    Represents a chunk of text extracted from a changelog file.
    """
    id : str
    text : str
    library : str
    section_type : str
    
