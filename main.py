import json, os, sys

M = {"happy": "yay", "sad": "hug", "tired": "rest", "anxious": "calm", "angry": "vent", "excited": "hype", "lonely": "alone", "bored": "game"}

def W(s):
    w, o = [], ""
    for c in s:
        if c.isalnum():
            o += c
        elif o:
            w.append(o)
            o = ""
    if o:
        w.append(o)
    return w

def N(s):
    return [w for w in W(s) if w != "I" and w[0].isupper()]

def S(d):
    m = {w.lower() for w in W(d["message"]) if len(w) > 2}
    r, s = [], set()
    for h in d["history"]:
        if h[:6] == "user: ":
            t = h[6:]
            if any(len(w) > 2 and w.lower() in m for w in W(t)):
                for n in N(t):
                    if n not in s:
                        s.add(n)
                        r.append(n)
    p = "Oh %s, %s!" % (d["name"], M[d["mood"]])
    if r:
        p += " I remember %s." % " ".join(r)
    p += " Tell me more, sweetheart."
    c = [h[11:] for h in d["history"] if h[:11] == "companion: "]
    if c and [w.lower() for w in W(p)] == [w.lower() for w in W(c[-1])]:
        p += " truly."
    e, s = [], set()
    for n in N(d["message"]):
        if n not in s:
            s.add(n)
            e.append("mentioned " + n)
    return {"reply": p, "remember": e}

i = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
f = sorted(x for x in os.listdir(i) if x.endswith(".in")) if os.path.isdir(i) else []
if f:
    d = json.load(open(os.path.join(i, f[0]), encoding="utf-8"))
    os.makedirs(o, exist_ok=True)
    open(os.path.join(o, f[0][:-3] + ".out"), "w", encoding="utf-8").write(json.dumps(S(d)) + "\n")
else:
    print(json.dumps(S(json.loads(sys.stdin.readline()))))
