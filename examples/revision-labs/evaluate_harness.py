"""Deterministic evaluation of the teaching harness."""
from harness_loop import Call, run, scripted

def evaluate(expected, actions):
    status, history = run(scripted(*actions), expected, {"lookup"})
    return {"completed": status == "complete",
            "status": status,
            "tool_calls": len(history)}

def main():
    cases = [
        ("normal", [Call("lookup", "P01"), "finish"], "complete"),
        ("no_evidence", ["finish"], "unverified"),
        ("wrong_code", [Call("lookup", "P02"), "finish"], "unverified"),
        ("denied", [Call("write", "P01"), "finish"], "unverified"),
        ("step_limit", [Call("lookup", "P01")]*4, "step_limit"),
    ]
    for name, actions, wanted in cases:
        result = evaluate("P01", actions)
        if result["status"] != wanted:
            raise AssertionError((name, result))
        print(name, result)
    print("evaluate_harness: 5 checks passed")

if __name__ == "__main__":
    main()
