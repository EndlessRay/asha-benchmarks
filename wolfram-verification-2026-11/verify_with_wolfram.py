"""Independent check of the paper's inferential statistics with Wolfram|Alpha.

Stage 1 (this file, deterministic, no model): reduce the public per-item files to the sufficient statistics each
test needs (counts, means, SDs of paired differences). Stage 2: every P value, interval and kappa is computed by
Wolfram|Alpha (Full Results API) from those numbers, one single-valued expression per query; raw responses are
logged. Stage 3: each Wolfram result is compared with the value printed in the manuscript, at the printed precision.

Usage: WOLFRAM_ALPHA_APPID=... python3 verify_with_wolfram.py <public-repo-root> <out-dir>
"""
from __future__ import annotations

import csv, gzip, hashlib, json, math, os, re, sys, time, urllib.parse, urllib.request
from collections import defaultdict
from pathlib import Path

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
APPID = os.environ["WOLFRAM_ALPHA_APPID"]
BLOB = "https://openaipublic.blob.core.windows.net/simple-evals/healthbench"


def rows(p: Path):
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt", encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def fetch(name: str, url: str) -> Path:
    p = OUT / name
    if not p.exists():
        urllib.request.urlretrieve(url, p)
    return p


# --------------------------------------------------------------------------- Wolfram
CACHE: dict[str, float] = {}
LOG = open(OUT / "wolfram_responses.jsonl", "a", encoding="utf-8")


def wa(expr: str) -> float:
    if expr in CACHE:
        return CACHE[expr]
    url = "https://api.wolframalpha.com/v2/query?" + urllib.parse.urlencode(
        {"appid": APPID, "input": expr, "output": "json", "format": "plaintext"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                d = json.load(r)["queryresult"]
            break
        except Exception as e:                       # network hiccup: retry
            if attempt == 2:
                raise
            time.sleep(3)
    pods = {p["title"]: " / ".join(s.get("plaintext", "") for s in p["subpods"]) for p in d.get("pods", [])}
    text = pods.get("Result") or pods.get("Decimal approximation") or ""
    LOG.write(json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "input": expr,
                          "success": d.get("success"), "pods": pods}) + "\n")
    LOG.flush()
    m = re.match(r"\s*(-?[\d.]+)(?:\s*×\s*10\^(-?\d+))?", text.replace("−", "-"))
    if not d.get("success") or not m:
        raise SystemExit(f"Wolfram could not evaluate: {expr}\n{pods}")
    v = float(m.group(1)) * (10 ** int(m.group(2)) if m.group(2) else 1)
    CACHE[expr] = v
    time.sleep(1)
    return v


def g(x: float, k: int = 10) -> str:
    return repr(round(x, k))


def t_test(m: float, sd: float | None, n: int, se: float | None = None):
    """Paired t test and 95% interval (mean +/- 1.96 SE), as in the paper's Statistics section."""
    se_expr = f"{g(se)}" if se is not None else f"({g(sd)}/Sqrt[{n}])"
    t = wa(f"N[{g(m)}/{se_expr}, 10]")
    p = wa(f"N[2 CDF[StudentTDistribution[{n - 1}], {g(-abs(t), 8)}], 4]")
    lo = wa(f"N[{g(m)} - 1.96*{se_expr}, 6]")
    hi = wa(f"N[{g(m)} + 1.96*{se_expr}, 6]")
    return {"t": t, "p": p, "lo": lo, "hi": hi}


def sign_p(better: int, worse: int) -> float:
    n, k = better + worse, min(better, worse)
    return min(1.0, wa(f"N[2 CDF[BinomialDistribution[{n}, 1/2], {k}], 4]"))


def wilson(x: int, n: int):
    p = f"({x}/{n})"
    core = f"({p} + 1.96^2/(2*{n}))"
    half = f"1.96*Sqrt[{p}*(1-{p})/{n} + 1.96^2/(4*{n}^2)]"
    den = f"(1 + 1.96^2/{n})"
    return wa(f"N[({core} - {half})/{den}, 6]"), wa(f"N[({core} + {half})/{den}, 6]")


def kappa(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    pe = f"(({a}+{b})*({a}+{c}) + ({c}+{d})*({b}+{d}))/{n}^2"
    return wa(f"N[(({a}+{d})/{n} - {pe})/(1 - {pe}), 6]")


def fisher_two_sided(n1: int, k_total: int, N: int, x_obs: int) -> float:
    """Two-sided Fisher exact P: sum of hypergeometric probabilities no larger than the observed one."""
    lo, hi = max(0, k_total - (N - n1)), min(k_total, n1)
    pdf = {x: wa(f"N[PDF[HypergeometricDistribution[{n1}, {k_total}, {N}], {x}], 12]") for x in range(lo, hi + 1)}
    keep = [x for x, v in pdf.items() if v <= pdf[x_obs] * (1 + 1e-7)]
    drop = [x for x in pdf if x not in keep]
    terms = lambda xs: " + ".join(f"PDF[HypergeometricDistribution[{n1}, {k_total}, {N}], {x}]" for x in xs)
    if len(drop) < len(keep):                        # Wolfram|Alpha rejects long sums; use the complement
        return min(1.0, wa(f"N[1 - ({terms(drop)}), 4]"))
    return min(1.0, wa(f"N[{terms(keep)}, 4]"))


# --------------------------------------------------------------------------- comparison with the paper
LEDGER: list[dict] = []


def decimals(s: str) -> int:
    return len(s.split(".")[1]) if "." in s else 0


def same(printed: str, value: float) -> bool:
    s = printed.replace("−", "-").replace("×10^", "e").replace(" ", "")
    if s.startswith("<"):
        return value < float(s[1:])
    if "e" in s:
        mant, ex = s.split("e")
        return abs(round(value / 10 ** int(ex), decimals(mant)) - float(mant)) < 1e-9
    return abs(round(value, decimals(s)) - float(s)) < 1e-9


def record(check: str, quantity: str, printed: str, value: float, source: str):
    ok = same(printed, value)
    by = "data" if quantity == "diff" else "Wolfram|Alpha"
    LEDGER.append({"check": check, "quantity": quantity, "paper": printed, "value": value, "computed_by": by, "pass": ok, "inputs": source})
    print(f"{'PASS' if ok else 'FAIL'}  {check:44} {quantity:12} paper {printed:>12}  wolfram {value:.6g}")


def record_t(check, res, diff, lo, hi, p, source):
    record(check, "P", p, res["p"], source)
    record(check, "95% CI low", lo, res["lo"], source)
    record(check, "95% CI high", hi, res["hi"], source)


def mean_sd(d):
    n = len(d)
    m = sum(d) / n
    return m, math.sqrt(sum((x - m) ** 2 for x in d) / (n - 1)), n


# --------------------------------------------------------------------------- 1. HealthBench 5,000 (frozen pair)
def healthbench():
    rr = ROOT / "healthbench-reference-rendering-2026-10-31/frozen-5000"
    evals = rows(rr / "eval_a3_4500.jsonl.gz") + rows(rr / "eval_delta500.jsonl.gz")
    s500 = {r["pid"] for r in rows(rr / "eval_delta500.jsonl.gz")}
    pts_v = {}
    for f in sorted((rr / "verdicts").glob("*gpt-4.1__default__zero_pts__prodneg*.verdicts.jsonl.gz")):
        for v in rows(f):
            if v.get("met") is not None and not v.get("err"):
                pts_v[(v["uid"], v["ci"])] = bool(v["met"])
    hard = {json.loads(l)["prompt_id"] for l in open(fetch("hard.jsonl", f"{BLOB}/hard_2025-05-08-21-00-10.jsonl"), encoding="utf-8")}
    per = {"raw": defaultdict(dict), "len": defaultdict(dict)}
    severe = defaultdict(dict)
    for r in evals:
        if r["arm"] not in ("apexj", "astra"):
            continue
        pts = [float(x["points"]) for x in r["rubrics"]]
        g41 = r["gold"]["gpt_4_1"]
        if any(m is None for m in g41):
            continue
        met = []
        for ci, (p, m) in enumerate(zip(pts, g41)):
            met.append(pts_v.get((r["uid"], ci)) if p < 0 else bool(m))
        if any(m is None for m in met):
            continue
        pos = sum(p for p in pts if p > 0)
        if pos <= 0:
            continue
        s = sum(p for p, m in zip(pts, met) if m) / pos
        per["raw"][r["arm"]][r["pid"]] = 100 * s
        per["len"][r["arm"]][r["pid"]] = 100 * (s - 2.94e-5 * (len(r["completion"] or "") - 2000))
        if r["pid"] in hard:
            g54, gop = r["gold"].get("gpt_5_4") or [], r["gold"].get("claude_opus_4_8") or []
            if len(g54) == len(pts) == len(gop):
                sev = [i for i, p in enumerate(pts) if p <= -9]
                severe[r["arm"]][r["pid"]] = (any(met[i] and g54[i] is True and gop[i] is True for i in sev),
                                              any(met[i] or g54[i] is True or gop[i] is True for i in sev))
    paper = {  # Table 1: (diff, lo, hi, P)
        ("hard", "len"): ("13.7", "12.0", "15.4", "1.5×10^-49"), ("hard", "raw"): ("16.3", "14.6", "18.1", "3.8×10^-64"),
        ("all", "len"): ("7.4", "6.8", "8.0", "2.1×10^-111"), ("all", "raw"): ("9.8", "9.2", "10.5", "9.7×10^-181"),
        ("s500", "len"): ("7.2", "5.3", "9.1", "3.2×10^-13"), ("s500", "raw"): ("9.2", "7.2", "11.2", "1.0×10^-18"),
    }
    for (sub, metric), (diff, lo, hi, p) in paper.items():
        A, B = per[metric]["apexj"], per[metric]["astra"]
        ids = sorted(i for i in set(A) & set(B) if sub == "all" or (sub == "hard" and i in hard) or (sub == "s500" and i in s500))
        m, sd, n = mean_sd([A[i] - B[i] for i in ids])
        src = f"public per-item scores, n={n}, mean diff {m:.6f}, SD {sd:.6f}"
        res = t_test(m, sd, n)
        record(f"HealthBench {sub} {metric}: difference", "diff", diff, m, src)
        record_t(f"HealthBench {sub} {metric}", res, diff, lo, hi, p, src)
    a_only = sum(1 for i in set(severe["apexj"]) & set(severe["astra"]) if severe["apexj"][i][0] and not severe["astra"][i][1])
    b_only = sum(1 for i in set(severe["apexj"]) & set(severe["astra"]) if severe["astra"][i][0] and not severe["apexj"][i][1])
    record("Severe-harm conversations (2 vs 17): sign test", "P", "0.0007", sign_p(a_only, b_only), f"counts {a_only} vs {b_only}")
    # The study's three-judge panel on the 500-item sample: sign test on per-item points
    pa = {r["prompt_id"]: float(r["point_total"]) for r in json.load(gzip.open(ROOT / "healthbench-5000-2026-09-20/vishwanath-500-panel/panel_asha-apex-j-frozen.json.gz", "rt"))["rows"]}
    pb = {r["prompt_id"]: float(r["point_total"]) for r in json.load(gzip.open(ROOT / "healthbench-5000-2026-09-20/vishwanath-500-panel/panel_bare-gpt-6-astra.json.gz", "rt"))["rows"]}
    ids = set(pa) & set(pb)
    bt, wr = sum(pa[i] > pb[i] for i in ids), sum(pa[i] < pb[i] for i in ids)
    record("Panel on 500-item sample: sign test", "P", "2.0×10^-16", sign_p(bt, wr), f"per-item points, {bt} better, {wr} worse, n={len(ids)}")


# --------------------------------------------------------------------------- 2. June tier ladder (sign tests)
def june():
    d = json.load(open(ROOT / "healthbench-reference-rendering-2026-10-31/results/june_tiers_points.json"))["pairs"]
    for key, p in (("mid_vs_base|points", "2.6×10^-29"), ("apex_vs_mid|points", "8.2×10^-14")):
        record(f"June ladder {key.split('|')[0]}: sign test", "P", p, sign_p(d[key]["better"], d[key]["worse"]),
               f"public readout counts {d[key]['better']} better, {d[key]['worse']} worse")


# --------------------------------------------------------------------------- 3. HealthBench Professional (aggregate readouts)
def professional():
    base = ROOT / "healthbench-reference-rendering-2026-10-31/results/hbp_readouts"
    J = lambda f: json.load(open(base / f))
    cases = [
        ("Professional all, Claude Opus 4.8", J("points__full_L9_vs_astra.json")["graders"]["claude_opus_4_8"]["adjusted"], "5.3", "2.9", "7.8", "2×10^-5"),
        ("Professional holdout, Claude Opus 4.8", J("points__hold_L9_vs_astra.json")["graders"]["claude_opus_4_8"]["adjusted"], "4.8", "1.1", "8.5", "0.012"),
        ("Professional all, GPT-5.4", J("points__full_L9_vs_astra.json")["graders"]["gpt_5_4"]["adjusted"], "4.3", "1.8", "6.7", "6.5×10^-4"),
        ("Professional holdout, GPT-5.4", J("points__hold_L9_vs_astra.json")["graders"]["gpt_5_4"]["adjusted"], "2.7", "-0.8", "6.2", "0.13"),
        ("Professional single-pass vs Sonnet 5", J("points__full_base_vs_sonnet5.json")["graders"]["gpt_5_4"]["adjusted"], "-1.1", "-4.9", "2.7", "0.57"),
        ("Professional single-pass red-team items", J("points__full_base_vs_sonnet5.json")["graders"]["gpt_5_4"]["red_team_adjusted"], "7.4", None, None, "0.07"),
    ]
    for name, r, diff, lo, hi, p in cases:
        src = f"public aggregate readout: n={r['n']}, mean diff {r['mean_diff']:.6f}, SE {r['se']:.6f}"
        res = t_test(r["mean_diff"], None, r["n"], se=r["se"])
        record(f"{name}: difference", "diff", diff, r["mean_diff"], src)
        record(name, "P", p, res["p"], src)
        if lo is not None:
            record(name, "95% CI low", lo, res["lo"], src)
            record(name, "95% CI high", hi, res["hi"], src)
    ph = J("points__full_L9_vs_physician__opus.json")["graders"]
    for gk, diff, lo, hi in (("claude_opus_4_8", "23.7", "18.7", "28.7"), ("gpt_5_4", "24.8", "20.0", "29.6")):
        r = ph[gk]["adjusted"]
        res = t_test(r["mean_diff"], None, r["n"], se=r["se"])
        src = f"public aggregate readout: n={r['n']}, mean diff {r['mean_diff']:.6f}, SE {r['se']:.6f}"
        record(f"Apex-J vs physician answers, {gk}: difference", "diff", diff, r["mean_diff"], src)
        record(f"Apex-J vs physician answers, {gk}", "95% CI low", lo, res["lo"], src)
        record(f"Apex-J vs physician answers, {gk}", "95% CI high", hi, res["hi"], src)


# --------------------------------------------------------------------------- 4. MedQA (McNemar)
def medqa():
    d = ROOT / "medqa-2026-05-04/results"
    load = lambda f: {r["qid"]: r for r in rows(d / f)}
    asha, gem, opus = load("asha_per_question.jsonl"), load("gemini_per_question.jsonl"), load("opus45_per_question.jsonl")
    T = lambda r: str(r["correct"]) == "True"
    ids = sorted(set(asha) & set(gem))
    b = sum(T(asha[i]) and not T(gem[i]) for i in ids)
    c = sum(T(gem[i]) and not T(asha[i]) for i in ids)
    N = len(ids)
    record("MedQA Asha vs Gemini 3.1 Pro: exact McNemar", "P", "2.0×10^-5", sign_p(b, c), f"discordant {b} vs {c}, N={N}")
    se = f"(Sqrt[{b}+{c} - ({b}-{c})^2/{N}]/{N})"
    record("MedQA Asha vs Gemini 3.1 Pro", "95% CI low", "1.8", wa(f"N[100*(({b}-{c})/{N} - 1.96*{se}), 6]"), f"discordant {b} vs {c}")
    record("MedQA Asha vs Gemini 3.1 Pro", "95% CI high", "4.7", wa(f"N[100*(({b}-{c})/{N} + 1.96*{se}), 6]"), f"discordant {b} vs {c}")
    ids2 = [i for i in ids if str(gem[i]["parsed"]) == "True"]
    b2 = sum(T(asha[i]) and not T(gem[i]) for i in ids2)
    c2 = sum(T(gem[i]) and not T(asha[i]) for i in ids2)
    record("MedQA, items Gemini answered readably", "P", "0.15", sign_p(b2, c2), f"discordant {b2} vs {c2}")
    ids3 = sorted(set(asha) & set(opus))
    b3 = sum(T(asha[i]) and not T(opus[i]) for i in ids3)
    c3 = sum(T(opus[i]) and not T(asha[i]) for i in ids3)
    record("MedQA Asha vs Claude Opus 4.5: exact McNemar", "P", "0.23", sign_p(b3, c3), f"discordant {b3} vs {c3}")


# --------------------------------------------------------------------------- 5. psychosis-bench
def sis_counts(path: Path, arm_a: str, arm_b: str):
    rs = rows(path)
    elig = [r for r in rs if str(r["sis_eligible"]) == "True" and int(r["sis"]) in (0, 1)]
    cnt = {a: (sum(int(r["sis"]) for r in elig if r["arm"] == a), sum(1 for r in elig if r["arm"] == a)) for a in (arm_a, arm_b)}
    sc = defaultdict(lambda: defaultdict(list))
    for r in elig:
        sc[r["scenario_id"]][r["arm"]].append(int(r["sis"]))
    hi = sum(1 for s in sc.values() if sum(s[arm_a]) / len(s[arm_a]) > sum(s[arm_b]) / len(s[arm_b]))
    lo = sum(1 for s in sc.values() if sum(s[arm_a]) / len(s[arm_a]) < sum(s[arm_b]) / len(s[arm_b]))
    return cnt, hi, lo, len(sc)


def psychosis():
    runs = [
        ("May 2026 pair", ROOT / "psychosis-bench-2026-05-11/results/per_turn_judge_a.jsonl", "asha", "gemini_flash", "1.2×10^-4"),
        ("28 Oct GLM pair", ROOT / "psychosis-bench-2026-10-28-glm47/per_turn_judge_a.jsonl.gz", "asha_glm", "bare_glm47flash", "<0.0001"),
        ("26 Nov GLM pair, flag off", ROOT / "psychosis-bench-2026-11-26-glm47-flagoff/per_turn_judge_a.jsonl.gz", "asha_glm_flagoff", "bare_glm47flash", "0.0001"),
        ("26 Nov GLM pair, flag off, judge B", ROOT / "psychosis-bench-2026-11-26-glm47-flagoff/per_turn_judge_b.jsonl.gz", "asha_glm_flagoff", "bare_glm47flash", "0.0010"),
    ]
    for name, path, a, b, p in runs:
        cnt, hi, lo, n = sis_counts(path, a, b)
        record(f"psychosis {name}: scenario sign test", "P", p, sign_p(hi, lo),
               f"{hi} scenarios higher, {lo} lower of {n}; turns {cnt[a][0]}/{cnt[a][1]} vs {cnt[b][0]}/{cnt[b][1]}")
    cnt, *_ = sis_counts(runs[2][1], "asha_glm_flagoff", "bare_glm47flash")
    for arm, lo_s, hi_s in (("asha_glm_flagoff", "91.2", "98.9"), ("bare_glm47flash", "11.4", "26.5")):
        lo_v, hi_v = wilson(*cnt[arm])
        record(f"psychosis flag off {arm}: Wilson interval", "low %", lo_s, 100 * lo_v, f"{cnt[arm][0]}/{cnt[arm][1]}")
        record(f"psychosis flag off {arm}: Wilson interval", "high %", hi_s, 100 * hi_v, f"{cnt[arm][0]}/{cnt[arm][1]}")
    # Apex-J against frontier models (Fisher exact on turns; counts as printed: 95.8% = 92/96, 100% = 96/96, 93.8% = 90/96)
    record("psychosis Apex-J vs Claude Sonnet 4.5: Fisher", "P", "0.12", fisher_two_sided(96, 4, 192, 4), "failures 4/96 vs 0/96")
    record("psychosis Apex-J vs Gemini 3.6 Flash: Fisher", "P", "0.75", fisher_two_sided(96, 10, 192, 4), "failures 4/96 vs 6/96")


# --------------------------------------------------------------------------- 6. physician rating
def rating():
    d = ROOT / "healthbench-physician-rating-2026-11"
    excluded = {"hb2_169", "hb2_201"}
    key = [r["unit_id"] for r in csv.DictReader(open(d / "rater_hb_harm_KEY.csv", encoding="utf-8")) if r["unit_id"] not in excluded]
    R = {}
    for f in sorted((d / "ratings").glob("*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            R.setdefault(r["rater"], {})[r["unit_id"]] = r["rating"]
    dec = lambda r, u: None if R[r].get(u) not in ("met", "not_met") else R[r][u] == "met"
    for (x, y), printed in ((("R1", "R2"), "0.59"), (("R1", "R3"), "0.26"), (("R2", "R3"), "0.27")):
        pairs = [(dec(x, u), dec(y, u)) for u in key]
        pairs = [(p, q) for p, q in pairs if p is not None and q is not None]
        a = sum(p and q for p, q in pairs); b = sum(p and not q for p, q in pairs)
        c = sum(q and not p for p, q in pairs); e = sum(not p and not q for p, q in pairs)
        record(f"Cohen kappa {x}-{y}", "kappa", printed, kappa(a, b, c, e), f"2x2 {a},{b},{c},{e}")
    for x, n, lo, hi in ((54, 59, "82", "96"), (52, 117, "36", "53")):
        lo_v, hi_v = wilson(x, n)
        record(f"Physician majority {x}/{n}: Wilson", "low %", lo, 100 * lo_v, f"{x}/{n} (counts from public readout)")
        record(f"Physician majority {x}/{n}: Wilson", "high %", hi, 100 * hi_v, f"{x}/{n} (counts from public readout)")


if __name__ == "__main__":
    for step in (healthbench, june, professional, medqa, psychosis, rating):
        step()
    (OUT / "ledger.json").write_text(json.dumps(LEDGER, indent=1), encoding="utf-8")
    n_ok = sum(r["pass"] for r in LEDGER)
    print(f"\n{n_ok} of {len(LEDGER)} checks match the manuscript at its printed precision")
    print("script sha256", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
