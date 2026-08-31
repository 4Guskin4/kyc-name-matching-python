"""Fuzzy name matching for KYC: ID document name vs the name typed in a form."""
import re
import unicodedata

__all__ = ["normalize_name", "jaro_winkler", "match_names"]

_TITLES = {"mr", "mrs", "ms", "miss", "dr", "prof", "sir", "mx"}


def normalize_name(name):
    text = unicodedata.normalize("NFKD", name)
    text = "".join(ch for ch in text if not unicodedata.combining(ch)).lower()
    tokens = [t for t in re.sub(r"[^a-z0-9]+", " ", text).split(" ") if t and t not in _TITLES]
    return tokens


def jaro_winkler(a, b):
    if a == b:
        return 1.0
    la, lb = len(a), len(b)
    if la == 0 or lb == 0:
        return 0.0
    dist = max(max(la, lb) // 2 - 1, 0)
    am, bm = [False] * la, [False] * lb
    matches = 0
    for i in range(la):
        for j in range(max(0, i - dist), min(lb, i + dist + 1)):
            if not bm[j] and a[i] == b[j]:
                am[i] = bm[j] = True
                matches += 1
                break
    if matches == 0:
        return 0.0
    k = trans = 0
    for i in range(la):
        if am[i]:
            while not bm[k]:
                k += 1
            if a[i] != b[k]:
                trans += 1
            k += 1
    t = trans // 2
    jaro = (matches / la + matches / lb + (matches - t) / matches) / 3
    if jaro <= 0.7:
        return jaro
    prefix = 0
    while prefix < min(4, la, lb) and a[prefix] == b[prefix]:
        prefix += 1
    return jaro + prefix * 0.1 * (1 - jaro)


def _token_score(t, u):
    if t == u:
        return 1.0
    if (len(t) == 1 or len(u) == 1) and t[0] == u[0]:
        return 0.9
    return jaro_winkler(t, u)


def match_names(a, b):
    ta, tb = normalize_name(a), normalize_name(b)
    if not ta or not tb:
        return {"score": 0.0, "verdict": "mismatch", "normalized": [" ".join(ta), " ".join(tb)]}
    sorted_score = jaro_winkler(" ".join(sorted(ta)), " ".join(sorted(tb)))
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    total = sum(max(_token_score(t, u) for u in long_) for t in short) / len(short)
    penalty = min(0.1, 0.02 * (len(long_) - len(short)))
    score = round(max(sorted_score, total - penalty), 4)
    verdict = "match" if score >= 0.92 else "review" if score >= 0.80 else "mismatch"
    return {"score": score, "verdict": verdict, "normalized": [" ".join(ta), " ".join(tb)]}
