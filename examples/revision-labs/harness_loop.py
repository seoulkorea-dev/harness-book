"""Offline teaching harness; no real model, network or file writes."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Call:
    name: str
    code: str

PROJECTS = {"P01": "개발", "P02": "검증"}

def dispatch(call, allowed):
    if call.name not in allowed or call.name != "lookup":
        return {"status": "denied"}
    if not isinstance(call.code, str) or len(call.code) != 3:
        return {"status": "invalid"}
    if call.code not in PROJECTS:
        return {"status": "not_found"}
    return {"status": "ok", "code": call.code,
            "value": PROJECTS[call.code]}

def run(model, expected, allowed, max_steps=4):
    history = []
    evidence = None
    for _ in range(max_steps):
        action = model(tuple(history))
        if isinstance(action, Call):
            result = dispatch(action, allowed)
            history.append(result)
            if result["status"] == "ok" and result["code"] == expected:
                evidence = result
        elif action == "finish":
            return ("complete" if evidence else "unverified", history)
        else:
            return ("invalid_action", history)
    return ("step_limit", history)

def scripted(*actions):
    items = iter(actions)
    return lambda history: next(items, "finish")

def test():
    assert run(scripted(Call("lookup", "P01"), "finish"),
               "P01", {"lookup"})[0] == "complete"
    assert run(scripted("finish"), "P01", {"lookup"})[0] == "unverified"
    assert run(scripted(Call("write", "P01"), "finish"),
               "P01", {"lookup"})[0] == "unverified"
    assert run(scripted(Call("lookup", "P02"), "finish"),
               "P01", {"lookup"})[0] == "unverified"
    assert run(scripted(Call("lookup", "P01"), "finish"),
               "P01", set())[0] == "unverified"
    assert run(scripted(Call("lookup", "P01")),
               "P01", {"lookup"}, 1)[0] == "step_limit"
    assert dispatch(Call("lookup", "P99"), {"lookup"})["status"] == "not_found"
    assert dispatch(Call("lookup", "long"), {"lookup"})["status"] == "invalid"
    print("harness_loop: 8 checks passed")

if __name__ == "__main__":
    test()
