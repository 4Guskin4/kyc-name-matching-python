import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from name_match import match_names

result = match_names('John A. Smith', 'Smith, John Adam')
print(result)
