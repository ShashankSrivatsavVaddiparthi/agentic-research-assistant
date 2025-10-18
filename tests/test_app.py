# Still to be implemented correctly. We should not be calling app.iface.launch
# again here since this test is to check if app.py is doing that?

import sys
import os
from unittest.mock import patch

# Add the src directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

import app

@patch("gradio.Interface.launch")  # Mock the Gradio launch method
def test_app_launch(mock_launch):
    """Test that app.py starts a Gradio server."""
    app.iface.launch()

    # Assert that the Gradio launch method was called
    mock_launch.assert_called_once()