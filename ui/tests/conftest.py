import os
import pytest
from pathlib import Path

@pytest.fixture(scope="session")
def snapshots_dir():
    p = Path("ui/snapshots")
    p.mkdir(parents=True, exist_ok=True)
    return p

@pytest.fixture
def snapshot_assertion(snapshots_dir):
    def _assert(image_bytes: bytes, name: str):
        target = snapshots_dir / name
        if not target.exists():
            target.write_bytes(image_bytes)
            assert True, "Baseline snapshot created"
        else:
            current = image_bytes
            baseline = target.read_bytes()
            assert current == baseline, f"Snapshot mismatch for {name}"
    return _assert
