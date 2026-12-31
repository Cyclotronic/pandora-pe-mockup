"""Paper check of the job format: does each sample hold together, and what could a bench run? Not product code."""
import copy, itertools, pathlib, re, tomllib
here = pathlib.Path(__file__).resolve().parent
STEPS = {"sweep", "read", "wait", "set", "hold", "ask", "gate", "repeat", "check", "adjust"}
CAPS = {"measure", "source", "sink", "read-environment", "provide-time"}
ANALYSES = {"slope-resistance", "drift", "allan", "three-cornered-hat", "time-deviation", "charge-integral", "coulombic-efficiency", "line", "acceptance", "reversal-difference"}


def flat(steps, depth=0):
    for s in steps:
        yield s, depth
        yield from flat(s.get("steps", []), depth + 1)


def strings(x):
    if isinstance(x, dict): return [s for v in x.values() for s in strings(v)]
    if isinstance(x, list): return [s for v in x for s in strings(v)]
    return [x] if isinstance(x, str) else []


def faults(j):
    out, roles, settings = [], j.get("roles", {}), j.get("settings", {})
    ratings, terms = j["uut"].get("ratings", []), j["uut"].get("terminals", [])
    steps = list(flat(j.get("steps", [])))
    names = [s["name"] for s, _ in steps]
    if len(set(names)) != len(names): out.append("two steps share a name")
    for s in strings(j):
        if s.startswith("$") and s[1:] not in settings: out.append(f"unknown setting {s}")
        if re.fullmatch(r"uut\.\w+", s) and s[4:] not in ratings: out.append(f"the UUT has no {s[4:]}")
    for n, r in roles.items():
        if r["capability"] not in CAPS: out.append(f"{n}: unknown capability")
        if r["capability"] in ("source", "sink") and "limit" not in r: out.append(f"{n}: an output needs a limit")
        for t in r.get("between", []):
            if t not in terms and t.split(".")[0] not in roles: out.append(f"{n}: the UUT has no terminal {t}")
    def known(role, where):
        if role.split(".")[0] not in roles: out.append(f"{where}: no role {role}")
    for s, depth in steps:
        w = s["name"]
        if s["do"] not in STEPS: out.append(f"{w}: unknown step {s['do']}")
        if s["do"] == "repeat" and depth: out.append(f"{w}: a repeat inside a repeat")
        for k in ("source", "role"):
            if k in s: known(s[k], w)
        if "outer" in s: known(s["outer"]["source"], w)
        for r in s.get("read", []) + s.get("streams", []):
            for q in (r["roles"] if isinstance(r, dict) else [r]): known(q, w)
        if s["do"] == "hold" and not ("until" in s and "at_most_s" in s): out.append(f"{w}: an output is held with no end or no longest time")
        for u in s.get("until", []):
            if "watch" in u: known(u["watch"], w)
        if s["do"] == "gate":
            if not s.get("text"): out.append(f"{w}: a gate that does not say what to do")
            for q in [*s.get("set", {}), *s.get("read", [])]:
                known(q, w)
                if q in roles and not roles[q].get("by_hand"): out.append(f"{w}: {q} is not worked by hand")
            if s.get("read") and not ("expect" in s and "within" in s): out.append(f"{w}: a typed reading with nothing to compare it with")
        if s["do"] == "read" and not (s.get("until") or s.get("count")): out.append(f"{w}: reading never ends")
        if s.get("after_restart") == "resume" and any(roles[r]["capability"] in ("source", "sink") for r in roles): out.append(f"{w}: resumes by itself with an output")
    for g in j.get("guards", []): known(g["watch"], "guard")
    if j["uut"]["kind"] == "battery-cell":
        for q in ("temperature", "dc_volts"):
            if not any(g["watch"].endswith(q) and g["then"] == "stop" for g in j.get("guards", [])): out.append(f"a battery needs a stop on {q}")
    for r in j.get("results", []):
        if r["use"] not in ANALYSES: out.append(f"{r['name']}: unknown analysis")
        for f in ([r["from"]] if isinstance(r["from"], str) else r["from"]):
            if f not in names: out.append(f"{r['name']}: no step {f}")
    if j["kind"] != "experiment" and "procedure" not in j: out.append("a calibration names its procedure")
    for r in j.get("simulated", {}).get("expect", {}):
        if r not in [x["name"] for x in j["results"]]: out.append(f"expects a result it does not make: {r}")
    if "expect" not in j.get("simulated", {}): out.append("no known answer to test against")
    return out


def why_not(j, r, b):
    """Why this instrument cannot fill this role, or nothing."""
    key = r["capability"]
    if not set(r["functions"]) <= set(b.get(key, [])) or not set(r.get("also_reads", [])) <= set(b.get("reads", [])): return "function"
    if b.get("by_hand") and not r.get("by_hand"): return "is worked by hand"
    if r.get("calibrated") and not b.get("calibrated"): return "not calibrated"
    limit = r.get("limit")
    if isinstance(limit, str) and limit.startswith("$"): limit = j["settings"][limit[1:]]["default"]
    if isinstance(limit, (int, float)) and limit > b.get("max_amps", float("inf")): return f"gives {b['max_amps']} A of the {limit} A needed"
    for q, need in r.get("resolves", {}).items():
        if b.get("resolves", {}).get(q, float("inf")) > need: return f"too coarse for {q}"
    return ""


def fit(j, bench):
    """One instrument for each role, no instrument twice. Returns the choice, or what is missing."""
    want, missing = [], []
    for n, r in j["roles"].items():
        if r.get("optional") or r.get("is_uut"): continue
        no = {i: why_not(j, r, b) for i, b in bench.items()}
        have = [i for i in bench if not no[i]]
        near = "; ".join(f"{bench[i]['name']} {w}" for i, w in no.items() if w and w != "function")
        if not have: missing.append(f"{n} ({', '.join(r['functions'])})" + (f" [{near}]" if near else ""))
        want.append((n, have))
    if missing: return None, "nothing for " + "; ".join(missing)
    for pick in itertools.product(*[h for _, h in want]):
        if len(set(pick)) == len(pick): return {n: bench[i]["name"] for (n, _), i in zip(want, pick)}, ""
    return None, "not enough separate instruments for " + ", ".join(n for n, _ in want)


if __name__ == "__main__":
    bench = tomllib.loads((here / "bench.toml").read_text(encoding="utf-8"))
    jobs = {p.stem: tomllib.loads(p.read_text(encoding="utf-8")) for p in sorted((here / "samples").glob("*.toml"))}
    bad = 0
    for n, j in jobs.items():
        f = faults(j); bad += len(f); who, why = fit(j, bench)
        print(f"{n}: {'holds together' if not f else f}\n    on this bench: {who or 'cannot run, ' + why}")
    b = jobs["battery-cycle"]
    def broken(change, base=b):
        x = copy.deepcopy(base); change(x); return faults(x)
    tries = {"no temperature stop": lambda x: x["guards"].pop(0), "charge never ends": lambda x: x["steps"][1]["steps"][0].pop("until"), "no longest time": lambda x: x["steps"][1]["steps"][0].pop("at_most_s"),
             "no current limit": lambda x: x["roles"]["charger"].pop("limit"), "misspelled role": lambda x: x["steps"][1]["steps"][2].update(role="laod"), "misspelled setting": lambda x: x["roles"]["load"].update(limit="$amps"),
             "resumes a charge by itself": lambda x: x["steps"][1]["steps"][0].update(after_restart="resume"), "result from a missing step": lambda x: x["results"][0].update({"from": "disharge"})}
    g = jobs["reference-by-hand"]
    gates = {"a gate that says nothing": lambda x: x["steps"][0].pop("text"), "typed reading, nothing to compare": lambda x: x["steps"][1].pop("expect"), "a gate on a connected instrument": lambda x: x["roles"]["detector"].pop("by_hand")}
    print("\nDeliberate mistakes in the battery job, then in the one done by hand:")
    for n, c, base in [(n, c, b) for n, c in tries.items()] + [(n, c, g) for n, c in gates.items()]:
        f = broken(c, base); bad += not f; print(f"  {n}: {f[0] if f else 'NOT CAUGHT'}")
    raise SystemExit(bool(bad))
