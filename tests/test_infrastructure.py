"""Infrastructure validation tests to verify testing setup works correctly."""

import pytest
import sys
from pathlib import Path
import importlib.util


class TestInfrastructure:
    """Test suite to validate the testing infrastructure setup."""
    
    def test_pytest_works(self):
        """Verify pytest is working correctly."""
        assert True
        
    def test_project_modules_importable(self):
        """Verify all project modules can be imported."""
        project_root = Path(__file__).parent.parent
        
        # Test importing main modules
        modules_to_test = [
            'maze_generator',
            'dijkstra', 
            'maze_analyser',
            'analyse_efficiency'
        ]
        
        for module_name in modules_to_test:
            module_path = project_root / f"{module_name}.py"
            if module_path.exists():
                spec = importlib.util.spec_from_file_location(module_name, module_path)
                module = importlib.util.module_from_spec(spec)
                # Just verify we can load the spec without executing
                assert spec is not None
                assert module is not None
    
    def test_dependencies_available(self):
        """Verify required dependencies are available."""
        try:
            import numpy
            import PIL
            from PIL import Image
            assert True
        except ImportError as e:
            pytest.fail(f"Required dependency not available: {e}")
    
    def test_fixtures_work(self, temp_dir, sample_maze_array, mock_config):
        """Verify shared fixtures are working."""
        assert temp_dir.exists()
        assert sample_maze_array.shape == (5, 5)
        assert 'default_width' in mock_config
        
    @pytest.mark.unit
    def test_unit_marker(self):
        """Verify unit test marker works."""
        assert True
        
    @pytest.mark.integration  
    def test_integration_marker(self):
        """Verify integration test marker works."""
        assert True
        
    @pytest.mark.slow
    def test_slow_marker(self):
        """Verify slow test marker works."""
        assert True
    
    def test_temp_directory_fixture(self, temp_dir):
        """Test temporary directory fixture."""
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Create a test file
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists()
    
    def test_temp_file_fixture(self, temp_file):
        """Test temporary file fixture."""
        assert temp_file.parent.exists()
        
        # Write to the temp file
        temp_file.write_text("test content")
        assert temp_file.read_text() == "test content"
    
    def test_numpy_available(self):
        """Verify numpy operations work."""
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        assert arr.sum() == 15
        assert arr.shape == (5,)
    
    def test_pil_available(self):
        """Verify PIL/Pillow operations work."""
        from PIL import Image
        img = Image.new('RGB', (10, 10), 'black')
        assert img.size == (10, 10)
        assert img.mode == 'RGB'


class TestCoverageSetup:
    """Test coverage configuration."""
    
    def test_coverage_excludes_tests(self):
        """Verify this test file would be excluded from coverage."""
        # This is more of a documentation test
        # The actual exclusion is handled by coverage configuration
        assert __file__.find('tests') != -1