"""Test helper for the revision files. Isme kuch edit nahi karna."""

import copy


def check(func, cases):
    """cases = [(args_tuple, expected), ...]"""
    print(f"--- {func.__name__} ---")
    passed = 0
    for args, expected in cases:
        shown = ", ".join(repr(a) for a in args)
        try:
            got = func(*copy.deepcopy(args))
        except Exception as e:
            print(f"  {func.__name__}({shown}) -> ERROR {type(e).__name__}: {e}")
            continue
        if got == expected and type(got) is type(expected):
            passed += 1
            print(f"  {func.__name__}({shown}) -> PASS")
        else:
            print(f"  {func.__name__}({shown}) -> FAIL (expected {expected!r}, got {got!r})")
    print(f"  Result: {passed}/{len(cases)}\n")
