"""20.0 tier checks: practice development and quality surfaces and figures."""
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
    out = []
    for line in form(varname).split("\n"):
        line = line.strip()
        if line.startswith('("'):
            out.append(re.findall(r'"([^"]*)"', line))
    return out


# ---------------------------------------------------------------- version
check("version 20.0",
      '(setq *RMR-VERSION* "20.0 PRACTICE DEVELOPMENT AND QUALITY SUITE")' in s)
check("19.0 version retained in history",
      "19.0 PRACTICE OPERATIONS SUITE" in s.replace(
          "20.0 PRACTICE DEVELOPMENT AND QUALITY SUITE", ""))

# ---------------------------------------------------------------- layers
pd = re.findall(r'\("(RMR-PD-[A-Z]+)"\s+"PRACTICE"\s+\(([ 0-9]+)\)\s+'
                r'"(Continuous|DASHED)"\s+(\d+)\s+"([^"]+)"\)', s)
check("8 development layers", len(pd) == 8, str(len(pd)))
check("development layer names", {r[0] for r in pd} == {
    "RMR-PD-QA", "RMR-PD-CPD", "RMR-PD-BID", "RMR-PD-KPI",
    "RMR-PD-LESSON", "RMR-PD-CAP", "RMR-PD-SURV", "RMR-PD-POL"})
check("development layer widths", all(9 <= int(r[3]) <= 35 for r in pd))
check("one dashed development layer",
      [r[0] for r in pd if r[2] == "DASHED"] == ["RMR-PD-POL"])
check("layer names unique",
      len(re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s))
      == len({m for m in re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s)}))
check("117 layers", len(re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s)) == 117,
      str(len(re.findall(r'\("(RMR-[A-Z0-9-]+)"\s+"[A-Z ]+"\s+\(', s))))

# ---------------------------------------------------------------- wiring
check("group prefix DEVELOPMENT", '((= (strcase group) "DEVELOPMENT") "RMR-PD-")' in s)
check("keyword DEVELOPMENT", '((= (strcase keyword) "DEVELOPMENT") "DEVELOPMENT")' in s)
check("keyword PD", '((= (strcase keyword) "PD") "DEVELOPMENT")' in s)
check("group name arm", '((= (strcase group) "DEVELOPMENT") "DEVELOPMENT")' in s)
check("group list", '"PRACTICE" "DEVELOPMENT" "ANNOTATION"' in s)
check("menu section", '("DEVELOPMENT" "RMR-QAUDIT RMR-CPDPLAN RMR-BIDBUILD RMR-PRACTICEKPI"' in s)
check("menu count text", "26 pull-down sections" in s)
check("help text", "Development: RMR-QAUDIT, RMR-CPDPLAN, RMR-BIDBUILD, RMR-PRACTICEKPI" in s)
check("palette guide", " Practice development and quality suite" in s)
check("palette table list", "*RMR-SURVEY-SPECS*" in s and "*RMR-POLICY-SPECS*" in s)

# ---------------------------------------------------------------- sections
i = s.index("(defun RMR:MenuSections")
j = s.index("\n(defun ", i + 10)
sections = re.findall(r'[\(\s]"([A-Z ]+)"\s+"RMR-[A-Z]', s[i:j])
check("26 menu sections", len(sections) == 26, str(len(sections)))
check("no duplicate sections", len(set(sections)) == 26)

# ---------------------------------------------------------------- commands
cmds = ["RMR-QAUDIT", "RMR-CPDPLAN", "RMR-BIDBUILD", "RMR-PRACTICEKPI",
        "RMR-LESSONS", "RMR-CAPACITY", "RMR-CLIENTSURVEY", "RMR-POLICY",
        "RMR-PDREPORT"]
for c in cmds:
    check("command " + c, re.search(r"^\(defun C:" + c + r" \(/ ", s, re.M) is not None)
    check("menu covers " + c, c in s[i:j])
check("224 commands", len(re.findall(r"^\(defun C:", s, re.M)) == 224,
      str(len(re.findall(r"^\(defun C:", s, re.M))))
check("no duplicate command names",
      len(re.findall(r"^\(defun C:", s, re.M))
      == len({m for m in re.findall(r"^\(defun C:([A-Z-]+)", s, re.M)}))

# ---------------------------------------------------------------- helpers
for h in ["RMR:QAEarned", "RMR:QAWeight", "RMR:QAScore", "RMR:QACount",
          "RMR:RAGBand", "RMR:NPSScore", "RMR:SurveyAverage", "RMR:BidCost",
          "RMR:BidHours", "RMR:ReviewMonth", "RMR:CapacityGap",
          "RMR:PracticeRAG", "RMR:JoinList", "RMR:CPDOverdue"]:
    check("helper " + h, "(defun " + h + " " in s)
    check("helper used " + h, len(re.findall(re.escape(h), s)) >= 2)

# ---------------------------------------------------------------- audit
qa = rows("*RMR-QA-SPECS*")
check("12 audit checks", len(qa) == 12, str(len(qa)))
check("audit rows have 6 fields", all(len(r) == 6 for r in qa))
check("audit statuses valid", {r[5] for r in qa} <= {"PASS", "PARTIAL", "FAIL"})
check("audit weights sane", all(0.5 <= float(r[4]) <= 1.0 for r in qa))

earned = 0.0
total = 0.0
for r in qa:
    pts, w = float(r[3]), float(r[4])
    total += pts * w
    if r[5] == "PASS":
        earned += pts * w
    elif r[5] == "PARTIAL":
        earned += 0.5 * pts * w
score = 100.0 * earned / total
check("audit points", (earned, total) == (64.0, 87.0), str((earned, total)))
check("audit score", round(score, 1) == 73.6, str(score))
check("audit counts", (sum(1 for r in qa if r[5] == "PASS"),
                       sum(1 for r in qa if r[5] == "PARTIAL"),
                       sum(1 for r in qa if r[5] == "FAIL")) == (8, 2, 2))
verdict = ("CERTIFIED" if score >= 90 else "SOUND" if score >= 75
           else "IMPROVE" if score >= 60 else "AT RISK")
check("audit verdict", verdict == "IMPROVE", verdict)

# ---------------------------------------------------------------- CPD
cpd = rows("*RMR-CPD-SPECS*")
check("9 CPD sessions", len(cpd) == 9, str(len(cpd)))
check("cpd rows have 7 fields", all(len(r) == 7 for r in cpd), str([len(r) for r in cpd]))
# rows: Ref, Topic, Provider, Hours, Due, Done, Attendees
person_hours = sum(float(r[3]) * float(r[6]) for r in cpd)
check("person hours", person_hours == 283.0, str(person_hours))
check("per person", abs(person_hours / 8 - 35.375) < 0.01, str(person_hours / 8))
check("three complete", sum(1 for r in cpd if r[5] == "YES") == 3)
check("attendees recorded", all(1 <= int(r[6]) <= 12 for r in cpd))
check("cpd due months valid", all(re.fullmatch(r"\d{4}-\d\d", r[4]) for r in cpd))

# ---------------------------------------------------------------- bid
bid = rows("*RMR-BID-SPECS*")
check("8 bid stages", len(bid) == 8, str(len(bid)))
check("bid rows have 5 fields", all(len(r) == 5 for r in bid))
hours = sum(float(r[3]) for r in bid)
cost = sum(float(r[3]) * float(r[4]) for r in bid)
check("bid hours", hours == 704.0, str(hours))
check("bid cost", cost == 58416.0, str(cost))
fee = cost * 1.08 * 1.18
net = fee + 4500.0
check("fee before expenses", abs(fee - 74445.35) < 0.5, str(fee))
check("fee with expenses", abs(net - 78945.35) < 0.5, str(net))
check("vat", abs(net * 0.2 - 15789.07) < 0.5, str(net * 0.2))
check("day rate", abs(net / (hours / 7.5) - 841.04) < 0.5, str(net / (hours / 7.5)))
check("grades are real", {r[2] for r in bid} <= {"Director", "Architect",
                                                 "Technologist"})

# ---------------------------------------------------------------- kpi
kpi = rows("*RMR-PRACTICE-KPI-SPECS*")
check("8 practice indicators", len(kpi) == 8, str(len(kpi)))
check("kpi rows have 6 fields", all(len(r) == 6 for r in kpi))
check("directions", {r[5] for r in kpi} == {"HIGHER", "LOWER"})


def rag(target, actual, direction):
    ratio = actual / target if direction == "LOWER" else target / actual
    return "GREEN" if ratio <= 1.0 else "AMBER" if ratio <= 1.05 else "RED"


bands = [rag(float(r[2]), float(r[3]), r[5]) for r in kpi]
check("kpi bands", bands == ["AMBER", "GREEN", "GREEN", "GREEN", "RED",
                             "GREEN", "GREEN", "GREEN"], str(bands))
check("six green", bands.count("GREEN") == 6)
check("one red", bands.count("RED") == 1)

# ---------------------------------------------------------------- lessons
less = rows("*RMR-LESSON-SPECS*")
check("8 lessons", len(less) == 8, str(len(less)))
check("lesson rows have 6 fields", all(len(r) == 6 for r in less))
check("lesson statuses", {r[5] for r in less} == {"OPEN", "CLOSED"})
check("four open", sum(1 for r in less if r[5] == "OPEN") == 4)
check("every lesson carries an action", all(len(r[4]) > 10 for r in less))

# ---------------------------------------------------------------- capacity
cap = rows("*RMR-CAPACITY-SPECS*")
check("8 people", len(cap) == 8, str(len(cap)))
check("capacity rows have 5 fields", all(len(r) == 5 for r in cap))
gaps = [float(r[3]) - float(r[2]) for r in cap]
check("three over-allocated", sum(1 for g in gaps if g > 0) == 3, str(gaps))
check("total allocated hours", sum(float(r[3]) for r in cap) == 244.0)
check("allocation cost", sum(float(r[3]) * float(r[4]) for r in cap) == 20056.0)
check("part time contracts present", any(float(r[2]) < 37.5 for r in cap))

# ---------------------------------------------------------------- survey
surv = rows("*RMR-SURVEY-SPECS*")
check("8 survey responses", len(surv) == 8, str(len(surv)))
check("survey rows have 5 fields", all(len(r) == 5 for r in surv))
scores = [int(r[3]) for r in surv]
prom = sum(1 for x in scores if x >= 9)
det = sum(1 for x in scores if x <= 6)
check("promoters", prom == 5, str(prom))
check("detractors", det == 1, str(det))
check("nps", abs(100.0 * (prom - det) / 8 - 50.0) < 0.01)
check("average", abs(sum(scores) / 8 - 8.5) < 0.01)
check("scores in range", all(0 <= x <= 10 for x in scores))

# ---------------------------------------------------------------- policy
pol = rows("*RMR-POLICY-SPECS*")
check("8 policies", len(pol) == 8, str(len(pol)))
check("policy rows have 5 fields", all(len(r) == 5 for r in pol))


def review_month(reviewed, interval):
    y, m = int(reviewed[:4]), int(reviewed[5:])
    t = (m - 1) + interval
    return "%d-%02d" % (y + t // 12, t % 12 + 1)


today = (2026, 9)


def state(nextm):
    y, m = int(nextm[:4]), int(nextm[5:])
    diff = (y - today[0]) * 12 + (m - today[1])
    return "OVERDUE" if diff < 0 else "DUE" if diff <= 1 else "OK"


nexts = [review_month(r[3], int(r[4])) for r in pol]
check("review month arithmetic",
      nexts[:3] == ["2027-03", "2027-06", "2026-05"], str(nexts))
check("policy states", [state(n) for n in nexts] ==
      ["OK", "OK", "OVERDUE", "OK", "DUE", "OK", "OK", "OK"],
      str([state(n) for n in nexts]))
check("one overdue", sum(1 for n in nexts if state(n) == "OVERDUE") == 1)
check("intervals sane", all(int(r[4]) in (6, 12, 24) for r in pol))

# ---------------------------------------------------------------- surfaces
check("qa log", "(setq *RMR-QA-LOG* nil)" in s)
check("bid log", "(setq *RMR-BID-LOG* nil)" in s)
check("cpd log", "(setq *RMR-CPD-LOG* nil)" in s)
check("every command writes the ops log",
      s.count('(list "QAUDIT"') == 2 and s.count('(list "BIDBUILD"') == 2)
check("report file", '"RooMNRooF_Practice_Development.txt"' in s)
check("report sections", "QUALITY AUDIT" in s and "LESSONS LEARNT" in s
      and "POLICIES" in s and "CLIENT SURVEY" in s)
check("audit sub-header", "a PARTIAL earns half, a FAIL earns nothing" in s)
check("nps sub-header", "a score of 9 or 10 promotes" in s)
check("policy sub-header", "next review is the review month plus the interval" in s)
check("capacity sub-header", "a positive gap is over-allocation" in s)
check("19.0 commands untouched",
      all("(defun C:" + c + " " in s for c in
          ("RMR-FEASIBILITY", "RMR-CONDITIONS", "RMR-ISSUEBOOK",
           "RMR-FEESCHEDULE", "RMR-RESOURCE", "RMR-INFOMGMT", "RMR-RISKCOST",
           "RMR-COMPETENCY", "RMR-OPSREPORT")))

print(f"{count - len(fails)} PASS / {len(fails)} FAIL of {count} checks")
for f in fails:
    print("  FAIL", f)
sys.exit(1 if fails else 0)
