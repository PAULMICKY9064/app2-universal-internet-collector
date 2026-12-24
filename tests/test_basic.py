"""Basic smoke tests for the launcher."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

def test_imports():
    from app.launcher import app, COLLECTION_ROOT
    assert app is not None
    assert isinstance(COLLECTION_ROOT, Path)

def test_tools_list():
    from app.launcher import TOOLS
    assert len(TOOLS) >= 3
    names = [t["name"] for t in TOOLS]
    assert "SearXNG Search" in names
