import sys
import os

# Add the src directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from utils.helpers import get_response

def test_get_response():
    """Test get_response with a valid query."""
    query = "What is task decomposition?"
    response = get_response(query)
    assert isinstance(response, str)
    assert len(response) > 0