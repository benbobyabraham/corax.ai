import pytest
from memory.qdrant_client import store, search

def test_store_and_search():
    # Test storing and retrieving a note
    test_note = "Remember to buy groceries"
    store(test_note, metadata={"source": "test"})
    
    # Search for the note
    results = search("groceries")
    
    assert len(results) > 0
    assert any(test_note in result["text"] for result in results)

def test_search_no_results():
    # Test searching for non-existent content
    results = search("this text definitely does not exist in the database")
    assert len(results) == 0

def test_metadata():
    # Test storing and retrieving with metadata
    test_note = "Call John about the meeting"
    metadata = {"source": "test", "priority": "high"}
    store(test_note, metadata=metadata)
    
    results = search("meeting")
    assert len(results) > 0
    
    found = False
    for result in results:
        if test_note in result["text"]:
            assert result["source"] == "test"
            assert result["priority"] == "high"
            found = True
            break
    
    assert found, "Metadata was not properly stored or retrieved"
