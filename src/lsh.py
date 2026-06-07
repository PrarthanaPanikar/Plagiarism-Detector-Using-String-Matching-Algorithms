import random
from typing import Dict, List, Set


class MinHasher:
    def __init__(self, n_hashes: int = 100, seed: int = 42):
        random.seed(seed)
        self.seeds = [random.randint(1, 2**31 - 1) for _ in range(n_hashes)]

    def signature(self, tokens: Set[str]) -> List[int]:
        if not tokens:
            return [2**31 - 1] * len(self.seeds)
        signature = []
        for seed in self.seeds:
            min_hash = min(hash(token + str(seed)) for token in tokens)
            signature.append(min_hash)
        return signature


class LSHIndex:
    def __init__(self, bands: int = 20, rows: int = 5):
        self.bands = bands
        self.rows = rows
        self.tables: List[Dict[int, List[str]]] = [dict() for _ in range(bands)]

    def _band_hash(self, band_signature: List[int]) -> int:
        return hash(tuple(band_signature))

    def add(self, doc_id: str, signature: List[int]) -> None:
        for band in range(self.bands):
            start = band * self.rows
            end = start + self.rows
            band_hash = self._band_hash(signature[start:end])
            self.tables[band].setdefault(band_hash, []).append(doc_id)

    def query(self, signature: List[int]) -> Set[str]:
        candidates = set()
        for band in range(self.bands):
            start = band * self.rows
            end = start + self.rows
            band_hash = self._band_hash(signature[start:end])
            candidates.update(self.tables[band].get(band_hash, []))
        return candidates
