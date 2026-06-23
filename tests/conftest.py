from __future__ import annotations

import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
BACKEND_ROOT = REPOSITORY_ROOT / "backend"
TEST_ROOT = REPOSITORY_ROOT / "tests"

test_suite_paths = [path for path in TEST_ROOT.iterdir() if path.is_dir()]

for path in (REPOSITORY_ROOT, BACKEND_ROOT, *test_suite_paths):
    path_text = str(path)
    if path_text not in sys.path:
        sys.path.insert(0, path_text)
