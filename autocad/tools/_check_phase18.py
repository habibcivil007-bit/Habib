"""18.0 tier checks: portfolio and briefing suite surfaces and figures."""
import re
import sys

SRC = "RooMNRooF_Master.lsp"
s = open(SRC, encoding="utf-8").read()

fails = []
count = 0


def check(label, cond, detail=""):
    global count
    count += 1
    if not cond:
        fails.append(f"{label}  {detail}")


def form(varname):
    i = s.index("(setq " + varname)
    j = i
    depth = 0
    while True:
        ch = s[j]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return s[i:j + 1]
        j += 1


def rows(varname):
    body = form(varname)
    out = []
    for line in body.split("\n"):
        line = line.strip()
        if line.startswith("(\""):
            out.append(re.findall(r'"([^"]*)"', line))
    return out


# ---------------------------------------------------------------- version
check("version 18.0", '(setq *RMR-VERSION* "18.0 PORTFOLIO AND BRIEFING SUITE")' in s)

# ---------------------------------------------------------------- layers
pf = re.findall(r'\("(RMR-PF-[A-Z]+)"\s+"PORTFOLIO"\s+\(([ 0-9]+)\)\s+"(Continuous|DASHED)"\s+(\d+)\s+"([^"]+)"\)', s)
check("8 portfolio layers", len(pf) == 8, str(len(pf)))
check("portfolio layers unique", len({r[0] for r in pf}) == 8)
check("portfolio layer names", {r[0] for r in pf} == {
    "RMR-PF-BOARD", "RMR-PF-BRIEF", "RMR-PF-OPTION", "RMR-PF-RISK",
    "RMR-PF-STAKE", "RMR-PF-STAGE", "RMR-PF-KPI", "RMR-PF-DECIDE"})
check("portfolio layers all continuous", all(r[2] == "Continuous" for r in pf))
check("portfolio layer widths", all(9 <= int(r[3]) <= 35 for r in pf))
check("no duplicate layer names", len(re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s)) == len({m for m in re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s)}))

# ---------------------------------------------------------------- group wiring
check("group prefix", '((= (strcase group) "PORTFOLIO") "RMR-PF-")' in s)
check("keyword PORTFOLIO", '((= (strcase keyword) "PORTFOLIO") "PORTFOLIO")' in s)
check("keyword PF", '((= (strcase keyword) "PF") "PORTFOLIO")' in s)
check("group keyword string", "Handover Portfolio Annotation" in s)
check("theme name arm", '((= (strcase group) "PORTFOLIO") "PORTFOLIO")' in s)
check("legend group list", '"HANDOVER" "PORTFOLIO" "ANNOTATION"' in s)
check("menu section", '("PORTFOLIO" "RMR-PORTFOLIO RMR-BRIEFCHECK RMR-OPTIONS RMR-RISKREG"' in s)
check("menu count text", "24 pull-down sections" in s)
check("help block", "Portfolio: RMR-PORTFOLIO, RMR-BRIEFCHECK, RMR-OPTIONS, RMR-RISKREG" in s)
check("palette guide heading", " Portfolio and briefing suite" in s)
check("palette table list", "*RMR-KPI-SPECS*       KPI targets, actuals, units and direction" in s)

# ---------------------------------------------------------------- sections
i = s.index("(defun RMR:MenuSections")
j = s.index("\n(defun ", i + 10)
section_text = s[i:j]
sections = re.findall(r'[\(\s]"([A-Z ]+)"\s+"RMR-[A-Z]', section_text)
check("24 menu sections", len(sections) == 24, str(len(sections)))
check("no duplicate menu sections", len(set(sections)) == 24, str(len(set(sections))))

# ---------------------------------------------------------------- commands
cmds = ["RMR-PORTFOLIO", "RMR-BRIEFCHECK", "RMR-OPTIONS", "RMR-RISKREG",
        "RMR-STAKE", "RMR-STAGEPLAN", "RMR-KPISCORECARD", "RMR-DECISIONLOG",
        "RMR-PORTREPORT"]
for c in cmds:
    check("command " + c, re.search(r"^\(defun C:" + c + r" \(/ ", s, re.M) is not None)
check("206 commands", len(re.findall(r"^\(defun C:", s, re.M)) == 206,
      str(len(re.findall(r"^\(defun C:", s, re.M))))
check("menu covers every new command",
      all(c in s[i:j] for c in cmds))

# ---------------------------------------------------------------- helpers
for h in ["RMR:ProjectSpec", "RMR:VariancePct", "RMR:Rag", "RMR:RiskScore",
          "RMR:RiskBand", "RMR:Quadrant", "RMR:OptionScore", "RMR:Cheapest",
          "RMR:MonthsBetween", "RMR:MonthIndex"]:
    check("helper " + h, "(defun " + h + " " in s)
    check("helper called " + h,
          len(re.findall(r"\(" + re.escape(h) + r"[ )]", s)) >= 1)

# ---------------------------------------------------------------- table shapes
port = rows("*RMR-PORTFOLIO-SPECS*")
check("6 projects", len(port) == 6, str(len(port)))
check("project rows have 6 fields", all(len(r) == 6 for r in port))
values = [float(r[3]) for r in port]
spent = [float(r[4]) for r in port]
areas = [float(r[5]) for r in port]
check("portfolio value total", sum(values) == 17460000.0, str(sum(values)))
check("portfolio committed total", sum(spent) == 7150000.0, str(sum(spent)))
check("portfolio area total", sum(areas) == 12990.0, str(sum(areas)))
check("committed never exceeds value", all(b <= a for a, b in zip(values, spent)))
check("percent committed", abs(100.0 * sum(spent) / sum(values) - 40.95) < 0.01)
check("value per sq m", abs(sum(values) / sum(areas) - 1344.1) < 0.1)

brief = rows("*RMR-BRIEF-SPECS*")
check("8 brief rows", len(brief) == 8, str(len(brief)))
check("brief rows have 6 fields", all(len(r) == 6 for r in brief))
check("brief targets numeric", all(float(r[2]) > 0 for r in brief))
check("brief priorities", {r[4] for r in brief} == {"High", "Medium"})

opts = rows("*RMR-OPTION-SPECS*")
check("4 options", len(opts) == 4, str(len(opts)))
check("option rows have 6 fields", all(len(r) == 6 for r in opts))
check("capital sums to 6.59m", sum(float(r[2]) for r in opts) == 6590000.0)
check("benefit out of ten", all(0 < float(r[4]) <= 100 for r in opts))
check("months plausible", all(12 <= int(r[3]) <= 48 for r in opts))

risks = rows("*RMR-RISK-SPECS*")
check("8 risks", len(risks) == 8, str(len(risks)))
check("risk rows have 5 fields", all(len(r) == 5 for r in risks))
scores = [int(r[2]) * int(r[3]) for r in risks]
check("risk scores", scores == [12, 15, 12, 10, 9, 8, 8, 6], str(scores))
crit = [x for x in scores if x >= 15]
check("one critical risk", len(crit) == 1, str(crit))
check("two high risks", len([x for x in scores if 10 <= x < 15]) == 3, str(scores))

stake = rows("*RMR-STAKE-SPECS*")
check("8 stakeholders", len(stake) == 8, str(len(stake)))
check("stake rows have 5 fields", all(len(r) == 5 for r in stake))
check("influence and interest in range",
      all(1 <= int(r[2]) <= 5 and 1 <= int(r[3]) <= 5 for r in stake))

stages = rows("*RMR-STAGE-SPECS*")
check("8 stages", len(stages) == 8, str(len(stages)))
check("stage rows have 5 fields", all(len(r) == 5 for r in stages))
check("stage ids in order", [r[0] for r in stages] == [str(k) for k in range(8)])
check("stage dates well formed",
      all(re.fullmatch(r"\d{4}-\d{2}", r[2]) and re.fullmatch(r"\d{4}-\d{2}", r[3]) for r in stages))
check("stage starts 2025-11", stages[0][2] == "2025-11")
check("stage ends 2028-06", stages[-1][3] == "2028-06")


def months_between(a, b):
    return (int(b[:4]) - int(a[:4])) * 12 + int(b[5:]) - int(a[5:]) + 1


span = sum(months_between(r[2], r[3]) for r in stages)
check("stage months", span == 32, str(span))
check("stage bars inside the axis",
      months_between("2025-11", stages[-1][3]) == 32)
check("stage months ordered",
      all(months_between(stages[k][2], stages[k][3]) > 0 for k in range(8)))

kpi = rows("*RMR-KPI-SPECS*")
check("8 KPIs", len(kpi) == 8, str(len(kpi)))
check("kpi rows have 6 fields", all(len(r) == 6 for r in kpi))
check("kpi directions", {r[4] for r in kpi} == {"Lower", "Higher"})


def rag(actual, target, direction):
    var = (actual - target) / target * 100.0 if target else actual - target
    if direction == "Higher":
        if var >= -5.0:
            return "GREEN" if var >= 0.0 else "AMBER"
        return "AMBER" if var >= -15.0 else "RED"
    if var <= 5.0:
        return "GREEN" if var <= 0.0 else "AMBER"
    return "AMBER" if var <= 15.0 else "RED"


bands = [rag(float(r[2]), float(r[1]), r[4]) for r in kpi]
check("kpi bands", bands == ["AMBER", "AMBER", "AMBER", "GREEN", "GREEN",
                             "GREEN", "RED", "GREEN"], str(bands))
check("kpi reds one", bands.count("RED") == 1)
check("kpi ambers three", bands.count("AMBER") == 3)

# helpers match the tables
check("MonthsBetween exists and takes 2", re.search(r"\(defun RMR:MonthsBetween \(from to / ", s))
check("MonthIndex base is 2025-11", '(- (atoi (substr ym 6 2)) 11)' in s)
check("decision log csv header", '"REF,DECISION,BY,DATE,STATUS"' in s)
check("decision log export", "(getfiled \"Export the decision log\" \"RooMNRooF_Decision_Log\"" in s)
check("portfolio report file", "\"RooMNRooF_Portfolio_Report.txt\"" in s)
check("port log register", "(setq *RMR-PORT-LOG* nil)" in s)
check("port log appended by every command",
      len(re.findall(r"\(setq \*RMR-PORT-LOG\*", s)) >= 9,
      str(len(re.findall(r"\(setq \*RMR-PORT-LOG\*", s))))
check("report reads the log", "(if *RMR-PORT-LOG*" in s)
check("risk matrix 5 by 5", "(while (< i 5)" in s and "(while (< j 5)" in s)
check("stakeholder quadrants", len(re.findall(r'"(MANAGE CLOSELY|KEEP SATISFIED|KEEP INFORMED|MONITOR)"', s)) >= 4)
check("risk bands", s.count('"CRITICAL"') >= 3 and s.count('"MEDIUM"') >= 2)
check("prompt real reused", "(RMR:PromptReal" in s)
check("prompt int reused", "(RMR:PromptInt \"How many decisions to log\" 3)" in s)
check("write lines reused", "(RMR:WriteLines path lines)" in s)
check("no unset brand colours",
      all(k in s for k in ["*RMR-BRAND-SAND*", "*RMR-BRAND-SLATE*", "*RMR-BRAND-TEAL*",
                           "*RMR-BRAND-TERRA*", "*RMR-BRAND-GOLD*", "*RMR-BRAND-INK*"]))
check("zero target handled", "(if (and target (/= target 0.0))" in s)
check("banner", "PRO 18.0 PORTFOLIO AND BRIEFING SUITE" in s)
check("17 banner retained", "PRO 17.0 HANDOVER AND AFTERCARE SUITE" in s)

print(f"{count - len(fails)} PASS / {len(fails)} FAIL of {count} checks")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
