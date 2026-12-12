"""Taproot Tree CLI: script leaves to merkle root.

Leaves are hex scripts. Outputs each TapLeaf hash,
the TapBranch merkle root, and an inclusion proof
for a chosen leaf. Combine the root with an internal
key using BIP341 tweaking in your wallet software.
"""
import argparse
import json
import sys

from taproot_tree.taproot_tree import (merkle_proof,
                                       merkle_root,
                                       tapleaf_hash,
                                       verify_proof)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="taproot-tree")
    parser.add_argument("leaves", nargs="+",
                        help="leaf scripts as hex")
    parser.add_argument("--proof", type=int, default=0,
                        help="leaf index to prove")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        scripts = [bytes.fromhex(h) for h in args.leaves]
    except ValueError:
        print("leaves must be hex", file=sys.stderr)
        return 1
    if not 0 <= args.proof < len(scripts):
        print("proof index out of range", file=sys.stderr)
        return 1
    hashes = [tapleaf_hash(s) for s in scripts]
    root = merkle_root(hashes)
    proof = merkle_proof(hashes, args.proof)
    ok = verify_proof(hashes[args.proof], proof, root)
    result = {
        "leaf_hashes": [h.hex() for h in hashes],
        "merkle_root": root.hex(),
        "proof_for_leaf": args.proof,
        "proof": [p.hex() for p in proof],
        "proof_verifies": ok,
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for i, h in enumerate(result["leaf_hashes"]):
            print(f"leaf {i}: {h}")
        print(f"root:   {result['merkle_root']}")
        print(f"proof for leaf {args.proof}: "
              f"{len(proof)} hashes, verifies: {ok}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
