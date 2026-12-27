"""Estimate pattern cycles on one finished panel. All lengths use one unit."""
import argparse
import json
import math


def cycles(width=None, height=None, horizontal=None, vertical=None, rotate=False):
    for length in (width, height, horizontal, vertical):
        if length is not None and (not math.isfinite(length) or length <= 0):
            raise ValueError("Lengths must be finite and positive. Omit unknowns.")
    if rotate:
        horizontal, vertical = vertical, horizontal
    result = {}
    for axis, span, repeat in (("across", width, horizontal), ("along", height, vertical)):
        if span is not None and repeat is not None:
            result[axis] = round(span / repeat, 6)
    if not result:
        raise ValueError("Provide at least one panel span and its matching repeat.")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("width", "height", "horizontal", "vertical"):
        parser.add_argument("--" + field, type=float)
    parser.add_argument("--rotate", action="store_true", help="Quarter turn the fabric")
    try:
        print(json.dumps(cycles(**vars(parser.parse_args()))))
    except ValueError as error:
        parser.error(str(error))
