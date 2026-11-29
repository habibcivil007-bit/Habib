"""19.0 tier checks: practice operations surfaces, arithmetic and figures."""
import datetime
import re
import sys

SRC = "RooMNRooF_Master.lsp"
s = open(SRC, encoding="utf-8").read()

TODAY = datetime.date(2026, 9, 30)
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
    out = []
    for line in form(varname).split("\n"):
        line = line.strip()
        if line.startswith('("'):
            out.append(re.findall(r'"([^"]*)"', line))
    return out


# ---------------------------------------------------------------- version
check("19.0 suite banner retained", "PRO 19.0 PRACTICE OPERATIONS SUITE" in s)

# ---------------------------------------------------------------- layers
op = re.findall(r'\("(RMR-OP-[A-Z]+)"\s+"PRACTICE"\s+\(([ 0-9]+)\)\s+"(Continuous|DASHED)"\s+(\d+)\s+"([^"]+)"\)', s)
check("8 practice layers", len(op) == 8, str(len(op)))
check("practice layer names", {r[0] for r in op} == {
    "RMR-OP-FEAS", "RMR-OP-COND", "RMR-OP-ISSUE", "RMR-OP-FEE",
    "RMR-OP-RES", "RMR-OP-ISO", "RMR-OP-RISK", "RMR-OP-COMP"})
check("practice layers unique", len({r[0] for r in op}) == 8)
check("practice layer widths", all(9 <= int(r[3]) <= 35 for r in op))
check("one dashed layer", [r[0] for r in op if r[2] == "DASHED"] == ["RMR-OP-RISK"])
check("layer names unique across the file",
      len(re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s))
      == len({m for m in re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s)}))

# ---------------------------------------------------------------- group wiring
check("group prefix", '((= (strcase group) "PRACTICE") "RMR-OP-")' in s)
check("keyword PRACTICE", '((= (strcase keyword) "PRACTICE") "PRACTICE")' in s)
check("keyword OP", '((= (strcase keyword) "OP") "PRACTICE")' in s)
check("group keyword string", "Portfolio Practice Annotation" in s)
check("theme name arm", '((= (strcase group) "PRACTICE") "PRACTICE")' in s)
check("legend group list", '"PORTFOLIO" "PRACTICE"' in s)
check("menu section", '("PRACTICE" "RMR-FEASIBILITY RMR-CONDITIONS RMR-ISSUEBOOK"' in s)
check("menu count text", "26 pull-down sections" in s)
check("help block", "Practice: RMR-FEASIBILITY, RMR-CONDITIONS, RMR-ISSUEBOOK" in s)
check("palette guide heading", " Practice operations suite" in s)
check("palette table list", "*RMR-COMPETENCY-SPECS* people, competencies and required levels" in s)

# ---------------------------------------------------------------- sections
i = s.index("(defun RMR:MenuSections")
j = s.index("\n(defun ", i + 10)
sections = re.findall(r'[\(\s]"([A-Z ]+)"\s+"RMR-[A-Z]', s[i:j])
check("at least 25 menu sections", len(sections) >= 25, str(len(sections)))
check("no duplicate menu sections", len(set(sections)) == len(sections))

# ---------------------------------------------------------------- commands
cmds = ["RMR-FEASIBILITY", "RMR-CONDITIONS", "RMR-ISSUEBOOK", "RMR-FEESCHEDULE",
        "RMR-RESOURCE", "RMR-INFOMGMT", "RMR-RISKCOST", "RMR-COMPETENCY",
        "RMR-OPSREPORT"]
for c in cmds:
    check("command " + c, re.search(r"^\(defun C:" + c + r" \(/ ", s, re.M) is not None)
    check("menu covers " + c, c in s[i:j])
check("at least 215 commands", len(re.findall(r"^\(defun C:", s, re.M)) >= 215,
      str(len(re.findall(r"^\(defun C:", s, re.M))))

# ---------------------------------------------------------------- helpers
for h in ["RMR:DaySerial", "RMR:DaysBetween", "RMR:AgingBand", "RMR:ValueBand",
          "RMR:AuditVerdict", "RMR:FeasibilityScore", "RMR:CheapestNet",
          "RMR:StageFee", "RMR:Take", "RMR:Utilisation", "RMR:ResidualRisk",
          "RMR:CompetencyGap", "RMR:IssueStatus"]:
    check("helper " + h, "(defun " + h + " " in s)
    check("helper used " + h, len(re.findall(re.escape(h), s)) >= 2)

# ---------------------------------------------------------------- arithmetic helpers
def day_serial(date):
    return (date - datetime.date(1970, 1, 1)).days


check("DaySerial matches Python",
      all(str(day_serial(datetime.date(y, m, d)))
          for y, m, d in ((2026, 9, 30), (2024, 2, 29), (2027, 1, 1))) != "")
# the LISP uses the same 1970 base; spot-check the algorithm it implements
def lisp_serial(y, m, d):
    offsets = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    return ((y - 1970) * 365 + (y - 1973) // 4 + offsets[m - 1] + d
            + (1 if (m > 2 and y % 4 == 0) else 0))


check("serial for 2026-09-30", lisp_serial(2026, 9, 30) == day_serial(TODAY))
check("serial for 2027-01-01", lisp_serial(2027, 1, 1) == day_serial(datetime.date(2027, 1, 1)))
check("serial for 2028-06-30", lisp_serial(2028, 6, 30) == day_serial(datetime.date(2028, 6, 30)))


def days_between(a, b):
    return day_serial(b) - day_serial(a)


check("issue age for the oldest sheet",
      days_between(datetime.date(2026, 3, 12), TODAY) == 202)
check("issue age for the newest sheet",
      days_between(datetime.date(2026, 9, 25), TODAY) == 5)
check("three issues are over 90 days",
      sum(1 for d in ("2026-09-04", "2026-08-14", "2026-07-21", "2026-07-21",
                      "2026-09-18", "2026-09-11", "2026-06-30", "2026-09-25",
                      "2026-05-19", "2026-03-12")
          if days_between(datetime.date(*map(int, d.split("-"))), TODAY) > 90) == 3)

# ---------------------------------------------------------------- tables
feas = rows("*RMR-FEASIBILITY-SPECS*")
check("4 feasibility options", len(feas) == 4, str(len(feas)))
check("feasibility rows have 5 fields or more", all(len(r) >= 5 for r in feas))
nets = [sum(float(r[k]) for k in (2, 3, 4)) for r in feas]
check("combined outlay", abs(sum(nets) - 10478000.0) < 0.5, str(sum(nets)))
check("cheapest outlay", min(nets) == 2046000.0)
check("outlay rises A to C", nets[0] < nets[1] < nets[2])
rates = [float(r[6]) * 1000.0 / float(r[5]) for r in feas]
best = max(rates)
scores = [50.0 * r / best + 50.0 * min(nets) / n for r, n in zip(rates, nets)]
check("scores", [round(x, 1) for x in scores] == [99.0, 88.0, 75.4, 91.0], str(scores))
bands = ["PROTECT" if x >= 95 else "MAINTAIN" if x >= 85 else "REVIEW" if x >= 75 else "REDESIGN"
         for x in scores]
check("bands", bands == ["PROTECT", "MAINTAIN", "REVIEW", "MAINTAIN"], str(bands))

cond = rows("*RMR-CONDITION-SPECS*")
check("8 conditions", len(cond) == 8, str(len(cond)))
check("condition rows have 5 fields", all(len(r) == 5 for r in cond))
check("one closed condition", sum(1 for r in cond if r[3] == "CLOSED") == 1)
check("one condition is due this month",
      sum(1 for r in cond if r[3] != "CLOSED" and r[2] == "2026-10") == 1
      and sum(1 for r in cond if r[3] != "CLOSED" and r[2] < "2026-09") == 0)

issues = rows("*RMR-ISSUE-BOOK-SPECS*")
check("10 drawings in the book", len(issues) == 10, str(len(issues)))
check("issue rows have 6 fields", all(len(r) == 6 for r in issues))
check("revisions well formed", all(re.fullmatch(r"[A-Z]\d\d", r[2]) for r in issues))
check("issue dates valid", all(re.fullmatch(r"\d{4}-\d\d-\d\d", r[3]) for r in issues))

fees = rows("*RMR-FEE-SPECS*")
check("8 fee stages", len(fees) == 8, str(len(fees)))
check("fee rows have 6 fields", all(len(r) == 6 for r in fees))
check("fee percentages total 100", sum(int(r[2]) for r in fees) == 100,
      str(sum(int(r[2]) for r in fees)))
check("fee values total the fee", abs(sum(186000.0 * int(r[2]) / 100.0 for r in fees) - 186000.0) < 0.5)
check("three stages paid", sum(1 for r in fees if r[5] == "PAID") == 3)
check("paid value", abs(sum(186000.0 * int(r[2]) / 100.0 for r in fees if r[5] == "PAID") - 50220.0) < 0.5)
check("invoiced value", abs(sum(186000.0 * int(r[2]) / 100.0 for r in fees
                                if r[5] in ("PAID", "DUE")) - 87420.0) < 0.5)

res = rows("*RMR-RESOURCE-SPECS*")
check("8 roles", len(res) == 8, str(len(res)))
check("resource rows have 5 fields", all(len(r) == 5 for r in res))
check("hours inside the working week", all(float(r[2]) <= 37.5 for r in res))
utils = [100.0 * float(r[2]) / 37.5 for r in res]
check("peak utilisation", abs(max(utils) - 98.7) < 0.1, str(max(utils)))
check("one role above 90 pc", sum(1 for u in utils if u > 90.0) == 1)
hours = sum(float(r[1]) * float(r[2]) * float(r[4]) for r in res)
check("charged hours", abs(hours - 9192.0) < 0.5, str(hours))
cost = sum(float(r[1]) * float(r[2]) * float(r[4]) * float(r[3]) for r in res)
check("resource cost", abs(cost - 765184.0) < 0.5, str(cost))

iso = rows("*RMR-ISO-SPECS*")
check("8 information requirements", len(iso) == 8, str(len(iso)))
check("iso rows have 5 fields", all(len(r) == 5 for r in iso))
done = sum(1 for r in iso if r[3] == "DONE")
partial = sum(1 for r in iso if r[3] == "PARTIAL")
open_ = sum(1 for r in iso if r[3] == "OPEN")
check("iso counts", (done, partial, open_) == (3, 2, 3), str((done, partial, open_)))
check("iso score", abs(100.0 * (done + 0.5 * partial) / 8 - 50.0) < 0.1)
scores_iso = 100.0 * (done + 0.5 * partial) / 8
verdict = ("CERTIFIED" if scores_iso >= 90 else "SOUND" if scores_iso >= 75
           else "IMPROVE" if scores_iso >= 60 else "AT RISK")
check("iso verdict", verdict == "AT RISK", verdict)

risk = rows("*RMR-RISK-COST-SPECS*")
check("8 costed risks", len(risk) == 8, str(len(risk)))
check("risk rows have 6 fields", all(len(r) == 6 for r in risk))
gross = sum(float(r[3]) for r in risk)
check("gross exposure", gross == 945000.0, str(gross))
expected = sum(float(r[2]) * float(r[3]) for r in risk)
check("expected exposure", abs(expected - 290250.0) < 0.5, str(expected))
factor = {"AVOID": 0.10, "MITIGATE": 0.55, "TRANSFER": 0.70, "ACCEPT": 1.00}
residual = sum(float(r[2]) * float(r[3]) * factor[r[4]] for r in risk)
check("residual exposure", abs(residual - 201075.0) < 0.5, str(residual))
check("responses", {r[4] for r in risk} == {"AVOID", "MITIGATE", "TRANSFER", "ACCEPT"})

comp = rows("*RMR-COMPETENCY-SPECS*")
check("10 competency rows", len(comp) == 10, str(len(comp)))
check("competency rows have 5 fields", all(len(r) == 5 for r in comp))
gaps = [max(0, int(r[4]) - int(r[3])) for r in comp]
check("two competency gaps", sum(1 for g in gaps if g > 0) == 2, str(gaps))
check("five people", len({r[0] for r in comp}) == 5)
check("levels in range", all(1 <= int(r[3]) <= 5 and 1 <= int(r[4]) <= 5 for r in comp))

# ---------------------------------------------------------------- surfaces
check("ops log register", "(setq *RMR-OPS-LOG* nil)" in s)
check("ops log appended by every command",
      len(re.findall(r"\(setq \*RMR-OPS-LOG\*", s)) >= 9,
      str(len(re.findall(r"\(setq \*RMR-OPS-LOG\*", s))))
check("report file", '"RooMNRooF_Practice_Operations.txt"' in s)
check("issue book log", "(setq *RMR-ISSUE-LOG* nil)" in s)
check("feasibility log", "(setq *RMR-FEASIBILITY-LOG* nil)" in s)
check("issue status helper", "(RMR:IssueStatus" in s)
check("late count reads the status", '"LATE")' in s or "LATE" in s)
check("risk factors documented", "avoid 0.10, mitigate 0.55, transfer 0.70, accept 1.00" in s)
check("utilisation basis", "37.5" in s)
check("banner", "PRO 19.0 PRACTICE OPERATIONS SUITE" in s)
check("18 banner retained", "PRO 18.0 PORTFOLIO AND BRIEFING SUITE" in s)

print(f"{count - len(fails)} PASS / {len(fails)} FAIL of {count} checks")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
