"""
Fixtures for setting up test data for evaluating the linereader package
"""

import concurrent.futures
from pathlib import Path
import json
import logging
import random
import shutil

import pytest


logger = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def random_files(tmp_path_factory) -> list[Path]:
    """
    Generates a subset of random files, we'll use jsonl as that style of
    file to represent something that benefits from parallelization when processing
    a file in discrete chunks
    """
    fields = [
        "ablation"
        "allow"
        "ample"
        "billards"
        "blast"
        "chest"
        "clinic"
        "coal"
        "credit"
        "document"
        "flow"
        "hover"
        "incongruous"
        "obfuscate"
        "obligation"
        "park"
        "power"
        "sandwich"
        "season"
        "transition"
    ]

    values = {
        "words": [
            "painful"
            "windy"
            "puncture"
            "knowledge"
            "stare"
            "stain"
            "stage"
            "beautiful"
            "promise"
            "whirl"
            "transport"
            "influence"
        ],
        "numbers": [10000 * random.random() + 1000 for _ in range(1000)],
    }

    def generate_object(fields: list[str], values: dict) -> dict:
        obj = {}
        for field in random.sample(fields, k=random.randint(1, len(fields))):
            if random.random() >= 0.50:
                obj[field] = random.sample(
                    values["words"], k=random.randint(1, len(values["words"]))
                )
            else:
                obj[field] = random.sample(
                    values["numbers"], k=random.randint(1, len(values["numbers"]))
                )
        return obj

    def generate_file(filename: Path, num_lines: int, fields: list[str], values: dict):
        logger.info("Generating file %s | #%s", filename, num_lines)
        with open(filename, "w", encoding="utf-8") as handle:
            for _ in range(num_lines):
                handle.write(f"{json.dumps(generate_object(fields, values))}\n")

    num_files = random.randint(3, 7)
    temp_directory_name = "jujutsu"
    temp_directory = tmp_path_factory.mktemp(temp_directory_name)

    futures = []
    files = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_files) as executor:
        for file_index in range(num_files):
            random_filename = f"node{file_index}"
            random_file = Path(temp_directory) / random_filename
            files.append(random_file)
            arguments = {
                "filename": random_file,
                "num_lines": random.randint(1000, 200000),
                "fields": fields,
                "values": values,
            }
            future = executor.submit(generate_file, **arguments)
            futures.append(future)

    concurrent.futures.wait(
        futures, timeout=None, return_when=concurrent.futures.ALL_COMPLETED
    )

    yield files
    shutil.rmtree(str(temp_directory))
