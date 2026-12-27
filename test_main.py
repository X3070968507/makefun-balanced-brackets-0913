"""Small checks for main.solve (run: python3 test_main.py)."""

from main import solve

CASES = [
    (b"()\n", b"true\n"),
    (b"([)]\n", b"false\n"),
    (b"\n", b"true\n"),
    (b"()\n\n", b"true\ntrue\n"),
    (b"   \n", b"true\n"),
    (b'"(\\" <x> [a]\n', b"false\n"),  # quotes/backslash/angle ignored
    (b"\xef\xbb\xbf()\x00\n", b"true\n"),  # BOM and NUL ignored
    ("(\x0b\x0c\u2028)\n".encode("utf-8"), b"true\n"),  # VT/FF/U+2028 in-line
    (b"((\n", b"false\n"),
    (b")(\n", b"false\n"),
    (b"{[()]}\nno brackets\n]\n", b"true\ntrue\nfalse\n"),
]


def main() -> None:
    for data, expected in CASES:
        got = solve(data)
        assert got == expected, (data, got, expected)
    deep = b"(" * 10800 + b")" * 10800 + b"\n"
    assert solve(deep) == b"true\n"
    faulty = b"(" * 10800 + b"]" + b")" * 10799 + b"\n"
    assert solve(faulty) == b"false\n"
    print(f"all {len(CASES) + 2} checks passed")


if __name__ == "__main__":
    main()
