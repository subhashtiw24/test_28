import subprocess
import sys
from pathlib import Path


def test_add_2_numbers():
    script = Path(__file__).with_name("add_2_numbers.py")
    result = subprocess.run(
        [sys.executable, str(script)],
        input="2\n3\n",
        capture_output=True,
        text=True,
        check=True,
    )

    assert "The sum is: 5.0" in result.stdout
