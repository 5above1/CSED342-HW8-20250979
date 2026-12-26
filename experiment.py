"""Problem 3 helper: train model_refined with some GPTConfig fields overridden.

train.py always builds GPTConfig() with its default values. This wrapper
changes those defaults for one run, so every ablation can be trained without
editing model_refined_config.py. The chosen values are stored in the
checkpoint, so evaluate.py and sample.py need no extra arguments.

Example:
    python experiment.py --set norm=pre pos=rope dropout=0.0 -- \\
        --out runs/p3_rope --lr 1e-3
Everything after "--" is passed to train.py unchanged.
"""
import argparse
import dataclasses
import functools
import sys

import model_refined
import train


def parse_overrides(pairs):
    types = {f.name: f.type for f in dataclasses.fields(model_refined.GPTConfig)}
    casts = {"int": int, "float": float, "str": str, int: int, float: float, str: str}
    overrides = {}
    for pair in pairs:
        name, _, value = pair.partition("=")
        if name not in types:
            raise SystemExit(f"Unknown GPTConfig field: {name}")
        overrides[name] = casts[types[name]](value)
    return overrides


def main():
    argv = sys.argv[1:]
    rest = []
    if "--" in argv:
        split = argv.index("--")
        argv, rest = argv[:split], argv[split + 1:]
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", nargs="*", default=[], metavar="FIELD=VALUE")
    args = parser.parse_args(argv)
    overrides = parse_overrides(args.set)
    # train.py calls module.GPTConfig() with no arguments.
    model_refined.GPTConfig = functools.partial(model_refined.GPTConfig, **overrides)
    print(f"GPTConfig overrides: {overrides}", flush=True)
    train.main(["--module", "model_refined", *rest])


if __name__ == "__main__":
    main()
