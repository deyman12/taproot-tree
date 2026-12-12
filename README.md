# Taproot Tree

Bitcoin Taproot script trees from the command line: TapLeaf hashes, sorted TapBranch merkle root, and inclusion proofs (BIP341 tagged hashing).

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/taproot-tree.git
```

## Usage

```bash
taproot-tree 5120<32-byte-xonly-key>ac 5120<other-key>ac --proof 0
taproot-tree deadbeef cafebabe --json
```

## Notes

- Branch hashing sorts each pair, so leaf order within a pair does not change the root.
- This computes the script-tree commitment. Tweaking an internal key and deriving the bc1p address belongs in wallet software.

## License

MIT
