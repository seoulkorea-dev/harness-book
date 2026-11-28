"""Offline delegation pattern, with separate input and evidence."""
from harness_loop import Call, dispatch

def lookup_worker(context):
    return dispatch(Call("lookup", context["code"]), {"lookup"})

def review_worker(context):
    result = context["lookup"]
    return (result.get("status") == "ok"
            and result.get("code") == context["expected"]
            and isinstance(result.get("value"), str))

def coordinator(code, lookup=lookup_worker, review=review_worker):
    result = lookup({"code": code})
    if not isinstance(result, dict):
        return "unverified"
    # Pass only the selected fields, never the whole parent context.
    selected = {k: result[k] for k in ("status", "code", "value") if k in result}
    verdict = review({"expected": code, "lookup": selected})
    # The coordinator checks the evidence in addition to the worker verdict.
    return "complete" if verdict is True and review_worker(
        {"expected": code, "lookup": selected}) else "unverified"

if __name__ == "__main__":
    assert coordinator("P01") == "complete"
    assert coordinator("P99") == "unverified"
    assert coordinator("P01", review=lambda _: False) == "unverified"
    assert coordinator("P01", lookup=lambda _: {"status":"ok","code":"P02","value":"검증"},
                       review=lambda _: True) == "unverified"
    print("delegation: 4 checks passed")
