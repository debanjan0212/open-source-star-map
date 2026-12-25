"""Asteroids that pass close to the Earth in the next 45 days, from NASA JPL, into sky.json.

python3 nasa.py sky.json              asks NASA itself
python3 nasa.py sky.json raw.json     uses numbers somebody already fetched: {"cad": {...}, "paths": {"2026 YP": [[utc, ra, dec, au], ...]}}
"""
import datetime as dt, json, re, sys, urllib.parse, urllib.request

CAD = "https://ssd-api.jpl.nasa.gov/cad.api?date-min={a}&date-max={b}&dist-max=0.02&sort=date"
HOR = "https://ssd.jpl.nasa.gov/api/horizons.api?"
UTC = dt.timezone.utc


def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        return r.read().decode()


def path(des, t):
    """Where one asteroid is every 6 hours, from 2 days before to 2 days after it passes."""
    q = {"format": "json", "COMMAND": f"'DES={des};'", "OBJ_DATA": "'NO'", "CENTER": "'500@399'", "START_TIME": f"'{t - dt.timedelta(2):%Y-%m-%d %H:%M}'",
         "STOP_TIME": f"'{t + dt.timedelta(2):%Y-%m-%d %H:%M}'", "STEP_SIZE": "'6h'", "QUANTITIES": "'1,20'", "ANG_FORMAT": "'DEG'", "CSV_FORMAT": "'YES'"}
    txt = json.loads(get(HOR + urllib.parse.urlencode(q)))["result"]
    rows = [r.split(",") for r in re.search(r"\$\$SOE\n(.*?)\$\$EOE", txt, re.S)[1].strip().splitlines()]
    return [[r[0].strip(), float(r[3]), float(r[4]), float(r[5])] for r in rows]


def when(s):
    s = re.sub(r"\s*(UTC|Z)$", "", s.strip()).replace("T", " ")[:16]
    for f in ("%Y-%b-%d %H:%M", "%Y-%m-%d %H:%M"):
        try: return dt.datetime.strptime(s, f).replace(tzinfo=UTC)
        except ValueError: pass
    raise ValueError(s)


def build(cad, paths, today):
    f = {k: i for i, k in enumerate(cad["fields"])}
    out = []
    for r in cad.get("data", []):
        des, t, au, v, h = r[f["des"]], when(r[f["cd"]]), float(r[f["dist"]]), float(r[f["v_rel"]]), float(r[f["h"]])
        p = [[when(a).strftime("%Y-%m-%dT%H:%MZ"), ra, de, d] for a, ra, de, d in paths.get(des, [])]
        # never show a path that does not agree with NASA's own closest distance
        ok = all(0 <= x[1] <= 360 and -90 <= x[2] <= 90 and 0 < x[3] < .2 for x in p) and p == sorted(p) and (not p or .97 < min(x[3] for x in p) / au < 1.25)
        out.append(dict(n=des, t=t.strftime("%Y-%m-%dT%H:%MZ"), au=au, v=round(v, 2), h=h, p=p if ok else []))
    return dict(at=today.isoformat(), src="NASA JPL", ast=out)


if __name__ == "__main__":
    now = dt.datetime.now(UTC)
    if len(sys.argv) > 2:
        raw = json.load(open(sys.argv[2])); cad, paths = raw["cad"], raw["paths"]
    else:
        cad = json.loads(get(CAD.format(a=(now - dt.timedelta(1)).date(), b=(now + dt.timedelta(45)).date())))
        i, paths = cad["fields"].index("cd"), {}
        for r in cad.get("data", []):
            if when(r[i]) < now + dt.timedelta(9): paths[r[0]] = path(r[0], when(r[i]))
    out = build(cad, paths, now.date())
    assert out["ast"] or cad.get("count") in (0, "0"), "NASA gave rows but none could be read"
    json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
    print(len(out["ast"]), "asteroids,", sum(bool(a["p"]) for a in out["ast"]), "with a path")
