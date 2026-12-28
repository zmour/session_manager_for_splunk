import json
from urllib.parse import quote


def end_user(service, row):
    user = (row.get("user") or "").strip()
    if not user:
        raise ValueError("user is required")
    r = service.get("/services/authentication/httpauth-tokens", count=0, output_mode="json")
    calls = []
    for e in json.loads(r.body.read()).get("entry", []):
        if e.get("content", {}).get("userName") == user:
            # the key stays inside the command; only a count is reported
            calls.append(("DELETE", "/services/authentication/httpauth-tokens/" + quote(e["name"], safe=""), {}, "session ended"))
    if calls:
        calls[-1] = calls[-1][:3] + (f"{len(calls)} session(s) of {user} ended",)
        calls[:-1] = [c[:3] + ("",) for c in calls[:-1]]
    return calls


OPS = {"end_user": end_user}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
