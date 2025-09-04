"""Shared pytest fixtures for the maze creator/solver project."""

import tempfile
import shutil
import os
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest
import numpy as np
from PIL import Image


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def temp_file():
    """Create a temporary file for tests."""
    temp_fd, temp_path = tempfile.mkstemp()
    os.close(temp_fd)
    yield Path(temp_path)
    try:
        os.unlink(temp_path)
    except FileNotFoundError:
        pass


@pytest.fixture
def sample_maze_array():
    """Create a small sample maze array for testing."""
    return np.array([
        [1, 0, 1, 1, 1],
        [1, 0, 1, 0, 1],
        [1, 1, 1, 0, 1],
        [0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1]
    ])


@pytest.fixture
def sample_small_maze():
    """Create a small 3x3 maze for testing."""
    maze = Image.new('RGB', (7, 7), 'black')
    pixels = maze.load()
    
    # Create a simple path pattern
    pixels[1, 0] = (255, 255, 255)  # entrance
    pixels[1, 1] = (255, 255, 255)
    pixels[1, 2] = (255, 255, 255)
    pixels[2, 2] = (255, 255, 255)
    pixels[3, 2] = (255, 255, 255)
    pixels[3, 3] = (255, 255, 255)
    pixels[3, 4] = (255, 255, 255)
    pixels[3, 5] = (255, 255, 255)
    pixels[5, 6] = (255, 255, 255)  # exit
    
    return maze


@pytest.fixture
def mock_image():
    """Create a mock PIL Image for testing."""
    mock_img = MagicMock(spec=Image.Image)
    mock_img.size = (100, 100)
    mock_pixels = {}
    
    def pixel_getter(key):
        return mock_pixels.get(key, (0, 0, 0))
    
    def pixel_setter(key, value):
        mock_pixels[key] = value
    
    mock_loader = Mock()
    mock_loader.__getitem__ = pixel_getter
    mock_loader.__setitem__ = pixel_setter
    mock_img.load.return_value = mock_loader
    
    return mock_img


@pytest.fixture
def mock_numpy_array():
    """Create a mock numpy array for testing."""
    return np.zeros((10, 10))


@pytest.fixture
def maze_dimensions():
    """Standard maze dimensions for testing."""
    return {
        'small': (5, 5),
        'medium': (20, 20),
        'large': (100, 100)
    }


@pytest.fixture
def sample_coordinates():
    """Sample coordinate pairs for testing pathfinding."""
    return {
        'start': (0, 0),
        'end': (4, 4),
        'middle': (2, 2),
        'invalid': (-1, -1),
        'out_of_bounds': (1000, 1000)
    }


@pytest.fixture(autouse=True)
def reset_random_seed():
    """Reset random seed before each test for reproducibility."""
    import random
    random.seed(42)
    np.random.seed(42)


@pytest.fixture
def mock_config():
    """Mock configuration for testing."""
    return {
        'default_width': 20,
        'default_height': 20,
        'default_image_format': 'PNG',
        'wall_color': (0, 0, 0),
        'path_color': (255, 255, 255),
        'solution_color': (255, 0, 0)
    }


@pytest.fixture
def capture_output():
    """Fixture to capture stdout/stderr output."""
    import io
    import sys
    from contextlib import redirect_stdout, redirect_stderr
    
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()
    
    class OutputCapture:
        def __init__(self):
            self.stdout = stdout_capture
            self.stderr = stderr_capture
            
        def __enter__(self):
            self._stdout_redirect = redirect_stdout(self.stdout)
            self._stderr_redirect = redirect_stderr(self.stderr)
            self._stdout_redirect.__enter__()
            self._stderr_redirect.__enter__()
            return self
            
        def __exit__(self, exc_type, exc_val, exc_tb):
            self._stdout_redirect.__exit__(exc_type, exc_val, exc_tb)
            self._stderr_redirect.__exit__(exc_type, exc_val, exc_tb)
    
    return OutputCapture()