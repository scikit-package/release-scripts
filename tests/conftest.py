import importlib.util
from pathlib import Path

import pytest

WORKFLOW_DIR = Path(__file__).parents[1] / ".github" / "workflows"


@pytest.fixture
def update_changelog():
    """Load update-changelog.py as a module."""
    spec = importlib.util.spec_from_file_location(
        "update_changelog", WORKFLOW_DIR / "update-changelog.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
