# KYC name matching: ID document vs form

Score how well the name on an ID matches the name on the form, without failing people for an accent or a missing middle name.

## Why

Every eKYC flow compares a typed name with the one read from the document, and a strict equality check rejects too many honest people: José vs Jose, 'Smith Robert' vs 'Robert Smith', 'John A. Smith' vs 'John Adam Smith'. This gives a score between 0 and 1 and a three-way verdict, so clear matches pass and the borderline ones go to a person.

## Example

```python
from name_match import match_names

result = match_names('John A. Smith', 'Smith, John Adam')
print(result)
```

Result:

```json
{
  "score": 0.9667,
  "verdict": "match",
  "normalized": [
    "john a smith",
    "smith john adam"
  ]
}
```

Or from the command line:

```bash
python -m name_match 'John A. Smith' 'Smith, John Adam'
```

## Quick start

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd kyc-name-matching-python
python -m unittest discover -s tests
```

## API

- `normalize_name(name)`
- `jaro_winkler(a, b)`
- `match_names(a, b)`

## How it works

- Normalises both names: strips accents, lower-cases, drops punctuation and titles such as Mr, Mrs and Dr.
- Scores the whole names with Jaro-Winkler after sorting the words, which makes word order irrelevant.
- Also scores word by word: each word of the shorter name is matched against the best word of the longer one, a lone initial counts as 0.9, and a small penalty applies for every word that is missing.
- The result is the better of the two scores. 0.92 and up is a match, 0.80 to 0.92 goes to review, anything lower is a mismatch.

## Caveats

- Names written in non-Latin scripts are not transliterated, so compare them after transliterating.
- The thresholds are starting points. Measure them on your own data before relying on them.
- It does not know about nicknames (Bill vs William) or name changes.

## Development

There are no test dependencies. Run `python -m unittest discover -s tests`; the cases are data in `tests/cases.json`, so adding one is a few lines of JSON.

## Related tools

Names read from a document are only as good as the reader. FaceOnLive's ID document recognition SDK extracts them from the ID image, and its face recognition SDK checks the person against the photo.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
