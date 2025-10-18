
from pathlib import Path
import time

from linereader import copen

import pytest


def test_cfile_construction(random_files: list[Path]):
    cache_file = copen(random_files[0])
    assert cache_file.current == 1
    assert cache_file.__pointer == 0
    assert cache_file.tell() == 0


def test_random_access(random_files: list[Path]):
    """
    Tests accessing a random line in the file
    """

@pytest.mark.skip()
def test_cfile(random_files: list[Path]):
    timing = {}
    for filepaths in random_files[1]:
        t0 = time.perf_counter()
        handle = copen(filepaths)
        for _ in handle.readline():
            pass
        handle.close()
        cache_time = time.perf_counter() - t0

        t0 = time.perf_counter()
        with open(filepaths, "r", encoding="utf-8") as handle:
            for _ in handle.readline():
                pass
        base_time = time.perf_counter() - t0
        timing[filepaths] = {
            "cache": cache_time,
            "base": base_time
        }
