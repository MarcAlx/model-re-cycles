"""Generate the SPEAK word and pronunciation lookup tables from words.json."""

import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
HEADER = HERE / "speak_tables.h"
WORDS = HERE / "words.json"

# This order matches the phone IDs used by the SPEAK DSP tables.
PHONE_IDS = {
    "SIL": 0,
    "AA": 1,
    "AE": 2,
    "AH": 3,
    "AO": 4,
    "AX": 5,
    "EH": 6,
    "ER": 7,
    "IH": 8,
    "IY": 9,
    "UH": 10,
    "UW": 11,
    "L": 12,
    "R": 13,
    "W": 14,
    "Y": 15,
    "M": 16,
    "N": 17,
    "NG": 18,
    "F": 19,
    "V": 20,
    "S": 21,
    "Z": 22,
    "SH": 23,
    "ZH": 24,
    "TH": 25,
    "DH": 26,
    "H": 27,
    "P": 28,
    "B": 29,
    "T": 30,
    "D": 31,
    "K": 32,
    "G": 33,
    "CH": 34,
}


def generated_tables():
    words = json.loads(WORDS.read_text(encoding="utf-8"))
    if len(words) != 128 or len({entry["word"] for entry in words}) != 128:
        raise ValueError("words.json must contain exactly 128 unique words")

    rows = []
    names = []
    for entry in words:
        word = entry["word"]
        phones = entry["phones"]
        if not word or len(word) > 9 or not phones or len(phones) > 13:
            raise ValueError(f"invalid word entry: {entry!r}")
        try:
            row = [PHONE_IDS["SIL"], *(PHONE_IDS[phone] for phone in phones), PHONE_IDS["SIL"], 255]
        except KeyError as error:
            raise ValueError(f"unknown phoneme {error.args[0]!r} in {word}") from error
        rows.append(row + [255] * (16 - len(row)))
        names.append(word)

    words_c = "static const u8 SP_WORDS[128][16]={" + ", ".join(
        "{" + ", ".join(map(str, row)) + "}" for row in rows
    ) + "};"
    names_c = "static const char SP_NAMES[128][10]={" + ", ".join(
        json.dumps(name) for name in names
    ) + "};"
    return words_c, names_c


def update_header(source):
    words_c, names_c = generated_tables()
    source, words_count = re.subn(
        r"static const u8 SP_WORDS\[128\]\[16\]=.*?;",
        words_c,
        source,
        count=1,
    )
    source, names_count = re.subn(
        r"static const char SP_NAMES\[128\]\[10\]=.*?;",
        names_c,
        source,
        count=1,
    )
    if words_count != 1 or names_count != 1:
        raise ValueError("speak_tables.h is missing a generated SPEAK word table")
    return source


def check_current():
    current = HEADER.read_text(encoding="utf-8")
    if update_header(current) != current:
        raise ValueError(f"{HEADER} is out of date; run {pathlib.Path(__file__).name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the header is out of date")
    args = parser.parse_args()

    current = HEADER.read_text(encoding="utf-8")
    expected = update_header(current)
    if args.check:
        if expected != current:
            print(f"{HEADER} is out of date; run {pathlib.Path(__file__).name}", file=sys.stderr)
            return 1
    else:
        HEADER.write_text(expected, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
