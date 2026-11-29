"""도서의 독립 교육용 모의 실행 샘플. 실제 모델, 외부 API 및 파일 쓰기 없음."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Call:
    name: str
    code: str

PROJECTS = {"P01": "개발", "P02": "검증"}

def dispatch(call, allowed):
    if call.name != "lookup" or call.name not in allowed:
        return {"status": "denied"}
    code = call.code
    if not isinstance(code, str) or len(code) != 3:
        return {"status": "invalid"}
    if code not in PROJECTS:
        return {"status": "not_found"}
    return {"status": "ok", "code": code, "value": PROJECTS[code]}

def run(model, expected, allowed, max_steps=4):
    history = []
    for _ in range(max_steps):
        action = model(tuple(dict(item) for item in history))
        if action == "finish":
            verified = any(
                item["status"] == "ok" and item.get("code") == expected
                for item in history
            )
            return ("complete" if verified else "unverified", history)
        if not isinstance(action, Call):
            return ("invalid_action", history)
        history.append(dispatch(action, allowed))
    return ("step_limit", history)

def scripted(*actions):
    pending = iter(actions)
    return lambda history: next(pending, "finish")

def test():
    cases = [
        ([Call("lookup", "P01"), "finish"], {"lookup"}, 4, "complete"),
        (["finish"], {"lookup"}, 4, "unverified"),
        ([Call("write", "P01"), "finish"], {"lookup"}, 4, "unverified"),
        ([Call("lookup", "P02"), "finish"], {"lookup"}, 4, "unverified"),
        ([Call("lookup", "P01"), "finish"], set(), 4, "unverified"),
        ([Call("lookup", "P01")], {"lookup"}, 1, "step_limit"),
    ]
    for actions, allowed, limit, expected_status in cases:
        status, _ = run(scripted(*actions), "P01", allowed, limit)
        if status != expected_status:
            raise AssertionError((expected_status, status))
    for code, expected_status in [("P99", "not_found"), ("long", "invalid")]:
        if dispatch(Call("lookup", code), {"lookup"})["status"] != expected_status:
            raise AssertionError(code)
    print("harness_loop: 8 checks passed")

if __name__ == "__main__":
    test()
