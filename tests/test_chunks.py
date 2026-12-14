import pytest

from changelog_impact_analyzer.chunks import (
    ChunkNotFoundError,
    find_chunk,
    get_chunk_text,
)
from changelog_impact_analyzer.models import Chunk


@pytest.fixture
def chunk() -> Chunk:
    # A fixture is reusable "arrange" code: any test that lists `chunk`
    # as a parameter gets a fresh copy.
    return Chunk(
        id="abc",
        text="orm_mode was renamed to from_attributes.",
        library="pydantic",
        section_type="breaking_change",
    )


def test_find_chunk_returns_chunk_when_present(chunk: Chunk) -> None:
    store = {"abc": chunk}
    assert find_chunk("abc", store) == chunk


def test_find_chunk_returns_none_when_missing() -> None:
    assert find_chunk("nope", {}) is None


def test_get_chunk_text_returns_text(chunk: Chunk) -> None:
    store = {"abc": chunk}
    assert get_chunk_text("abc", store) == "orm_mode was renamed to from_attributes."


def test_get_chunk_text_raises_when_missing() -> None:
    with pytest.raises(ChunkNotFoundError):
        get_chunk_text("nope", {})