def check_count(expected, executed):
    return expected > 0 and expected == executed


def verify(expected, executed, failures):
    return check_count(expected, executed) and failures == 0


def main():
    cases = [
        (3, 3, 0, True),
        (3, 0, 0, False),
        (3, 2, 0, False),
        (0, 0, 0, False),
        (3, 3, 1, False),
    ]
    for expected, executed, failures, wanted in cases:
        actual = verify(expected, executed, failures)
        assert actual == wanted, (expected, executed, failures, actual)
    print(f"검증 조건 {len(cases)}건 통과")


if __name__ == "__main__":
    main()
