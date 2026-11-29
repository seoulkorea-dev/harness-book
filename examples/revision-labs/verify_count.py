"""검사 건수와 실패 건수를 확인하는 교육용 샘플."""
def verify(expected, executed, failures):
    return expected > 0 and executed == expected and failures == 0

if __name__ == "__main__":
    cases = [
        (3, 3, 0, True),
        (3, 0, 0, False),
        (3, 2, 0, False),
        (0, 0, 0, False),
        (3, 3, 1, False),
    ]
    for expected, executed, failures, wanted in cases:
        if verify(expected, executed, failures) != wanted:
            raise AssertionError((expected, executed, failures))
    print("검증 조건 5건 통과")
