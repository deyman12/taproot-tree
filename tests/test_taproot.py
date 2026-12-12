import sys
sys.path.insert(0, "src")
from taproot_tree.taproot_tree import (merkle_proof,
                                       merkle_root,
                                       tapleaf_hash,
                                       verify_proof)


def test_tree_and_proofs():
    scripts = [bytes([i]) * 10 for i in range(4)]
    hashes = [tapleaf_hash(s) for s in scripts]
    root = merkle_root(hashes)
    for i in range(4):
        proof = merkle_proof(hashes, i)
        assert len(proof) == 2
        assert verify_proof(hashes[i], proof, root)
    forged = tapleaf_hash(b"forged")
    assert not verify_proof(forged, merkle_proof(hashes, 0),
                            root)


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
