"""Shared deliverable completeness and engineering sanity audit script builder."""

from __future__ import annotations

import base64
import json


_AUDIT_TEMPLATE = r'''
import glob, json, os, py_compile, re, subprocess, sys, tempfile, zipfile

PATHS = __PATHS__
WORKDIR = __WORKDIR__
INSTRUCTION = __INSTRUCTION__

errors = []
notes = []

def check_stub_text(txt, label):
    low = txt.lower()
    for bad in ("notimplementederror", "dummy excel", "dummy file", "lorem ipsum"):
        if bad in low:
            errors.append(f"Stub marker '{bad}' found in {label}")
    for bad in ("TODO", "FIXME"):
        if bad in txt:
            notes.append(f"Note: '{bad}' in {label}")

def inspect_tabular_text(txt, label, ext):
    check_stub_text(txt, label)
    lines = [l for l in txt.splitlines() if l.strip()]
    if ext == ".csv":
        if len(lines) <= 1:
            errors.append(f"CSV {label} has only {len(lines)} row(s)")
        elif any(k in label.lower() for k in ("register", "schedule", "disposition", "wire", "cable", "takeoff", "revision", "index", "log", "plan")) and len(lines) < 4:
            errors.append(f"Schedule/index/register CSV {label} looks like a stub ({len(lines)} lines, need >= 4)")
        if any(";..." in l or ",..." in l or l.strip().endswith("...") for l in lines):
            errors.append(f"CSV {label} contains ellipsis ('...') placeholder truncation")

def inspect_xlsx(path, label, text_chunks):
    try:
        import openpyxl
    except ImportError:
        return
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        sheet_rows = {}
        for name in wb.sheetnames:
            ws = wb[name]
            nonempty = 0
            for row in ws.iter_rows(values_only=True):
                vals = [str(v).strip() for v in row if v is not None and str(v).strip() != ""]
                if vals:
                    nonempty += 1
                    line = " ".join(vals)
                    text_chunks.append(line)
                    check_stub_text(line, f"{label}!{name}")
            sheet_rows[name] = nonempty
            lname = (label + " " + name).lower()
            min_rows = 5 if "register" in lname else 3
            if any(k in lname for k in ("register", "schedule", "disposition", "wire", "cable", "takeoff", "revision", "foundation")) and nonempty < min_rows:
                errors.append(f"Stub/empty Excel sheet '{name}' in {label} has only {nonempty} non-empty row(s) (need >= {min_rows}) — extract ALL rows from project docs")
        if sheet_rows and max(sheet_rows.values()) <= 2:
            errors.append(f"Excel workbook {label} has <= 2 rows across all sheets ({sheet_rows}) — do not submit dummy sheets")
        wb.close()
    except Exception as e:
        errors.append(f"Corrupt/unreadable xlsx {label}: {e}")

def inspect_json(raw, label, text_chunks):
    text_chunks.append(raw)
    check_stub_text(raw, label)
    try:
        obj = json.loads(raw)
    except Exception as e:
        errors.append(f"Invalid JSON {label}: {e}")
        return
    if not obj:
        errors.append(f"Empty JSON object/list in {label}")
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            if "cost" in str(k).lower() and isinstance(v, (int, float)) and v < 0:
                errors.append(f"Negative sentinel {k}={v} in {label}")

def inspect_ifc(path, label):
    try:
        import ifcopenshell, ifcopenshell.geom
    except ImportError:
        return
    try:
        ifc = ifcopenshell.open(path)
        units = ifc.by_type("IfcUnitAssignment")
        if not units:
            errors.append(f"IFC {label} missing IfcUnitAssignment")
        try:
            import ifcopenshell.validate as _ifc_val
            _log = _ifc_val.json_logger()
            _ifc_val.validate(ifc, _log)
            if _log.statements:
                first = _log.statements[0].get("message", str(_log.statements[0]))
                errors.append(f"IFC {label} has {len(_log.statements)} EXPRESS/schema violation(s), first: {first}")
        except ImportError:
            pass
        prods = ifc.by_type("IfcProduct")
        geom_prods = [p for p in prods if getattr(p, "Representation", None)]
        if not geom_prods:
            errors.append(f"IFC {label} has 0 products with 3D Representation (empty geometry)")
            return
        if any(k in INSTRUCTION.lower() for k in ("mep", "cable_tray", "busway", "chw_pipe", "routing")):
            mep_cls = ("IfcFlowSegment", "IfcCableCarrierSegment", "IfcPipeSegment", "IfcDuctSegment", "IfcDistributionFlowElement", "IfcBuildingElementProxy")
            mep_prods = [p for cls in mep_cls for p in ifc.by_type(cls) if getattr(p, "Representation", None)]
            if not mep_prods:
                errors.append(f"IFC {label} has 0 MEP routing geometry segments (only furniture/structural elements found)")
        st = ifcopenshell.geom.settings()
        built = 0
        for p in geom_prods[:40]:
            sh = ifcopenshell.geom.create_shape(st, p)
            if len(sh.geometry.verts) > 0:
                built += 1
        if built == 0:
            errors.append(f"IFC {label} produced 0 valid 3D vertices via ifcopenshell.geom")
    except Exception as e:
        errors.append(f"IFC geometry/schema error in {label}: {e}")

def inspect_file(path, label, text_chunks):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".zip":
        try:
            with zipfile.ZipFile(path) as z:
                bad = z.testzip()
                if bad is not None:
                    errors.append(f"Corrupt zip entry {bad} in {label}")
                    return
                names = [n for n in z.namelist() if not n.endswith("/") and not os.path.basename(n).startswith("~$")]
                if not names:
                    errors.append(f"Empty zip archive {label}")
                    return
                with tempfile.TemporaryDirectory() as td:
                    z.extractall(td)
                    for n in names:
                        mp = os.path.join(td, n)
                        if os.path.isfile(mp):
                            inspect_file(mp, f"{label}:{n}", text_chunks)
        except Exception as e:
            errors.append(f"Invalid zip {label}: {e}")
    elif ext == ".xlsx":
        inspect_xlsx(path, label, text_chunks)
    elif ext == ".json":
        inspect_json(open(path, errors="ignore").read(), label, text_chunks)
    elif ext == ".ifc":
        inspect_ifc(path, label)
    elif ext == ".py":
        txt = open(path, errors="ignore").read()
        check_stub_text(txt, label)
        try:
            py_compile.compile(path, doraise=True)
        except Exception as e:
            errors.append(f"Python syntax error in {label}: {e}")
            return
        if "ifcopenshell" in txt and os.path.basename(path) == "solution.py":
            tmp_ifc = "/tmp/_audit_gen.ifc"
            if os.path.exists(tmp_ifc):
                os.remove(tmp_ifc)
            try:
                cp = subprocess.run([sys.executable, path, tmp_ifc], capture_output=True, text=True, timeout=25)
                if cp.returncode != 0:
                    errors.append(f"{label} failed when run: {(cp.stderr or cp.stdout)[-300:]}")
                elif os.path.exists(tmp_ifc):
                    inspect_ifc(tmp_ifc, f"{label}->ifc")
            except Exception as e:
                notes.append(f"Skipped exec of {label}: {e}")
    elif ext in (".csv", ".md", ".txt", ".dxf", ".yaml", ".yml"):
        txt = open(path, errors="ignore").read()
        text_chunks.append(txt)
        inspect_tabular_text(txt, label, ext)

targets = list(PATHS) if PATHS is not None else []
if not targets:
    if "submission.zip" in INSTRUCTION and os.path.isdir(WORKDIR):
        targets.append(os.path.join(WORKDIR, "output", "submission.zip"))
    for mp in re.findall(r"(?:/filesystem|/app/files|output)/[A-Za-z0-9_./-]+\.(?:pdf|docx|xlsx|ifc|csv|zip|py|md)", INSTRUCTION):
        cand = mp if os.path.isabs(mp) else os.path.join(WORKDIR, mp)
        if cand not in targets:
            targets.append(cand)
    for base in [os.path.join(WORKDIR, "output"), "/app/files"]:
        if os.path.isdir(base):
            for dp, _, fns in os.walk(base):
                if "/." in dp or "__pycache__" in dp:
                    continue
                for fn in sorted(fns):
                    fp = os.path.join(dp, fn)
                    if fp not in targets and (dp.endswith("/output") or fn.endswith((".ifc", ".zip")) or fn == "solution.py"):
                        targets.append(fp)

targets = [os.path.abspath(p) if os.path.isabs(p) else os.path.abspath(os.path.join(WORKDIR, p)) for p in targets]
targets = list(dict.fromkeys(targets))

if not targets:
    errors.append(f"No output deliverables found under {WORKDIR}/output or /app/files")

text_chunks = []
for p in targets:
    if not os.path.exists(p):
        errors.append(f"Missing deliverable: {p}")
    elif os.path.getsize(p) == 0:
        errors.append(f"Empty (0 byte) deliverable: {p}")
    else:
        inspect_file(p, p, text_chunks)

req_ids = set()
seq_ids = set()
doc_texts = [INSTRUCTION]
if os.path.isdir(WORKDIR):
    for dp, _, fns in os.walk(WORKDIR):
        if "/output" in dp or "/tests" in dp or "/." in dp:
            continue
        for fn in fns:
            if fn.lower().endswith((".md", ".txt", ".csv")):
                fp = os.path.join(dp, fn)
                if os.path.getsize(fp) <= 262144:
                    doc_texts.append(open(fp, errors="ignore").read())
all_docs = "\n".join(doc_texts)
for m in re.findall(r"\bR-(?:[A-Z0-9]{2,}-)*[A-Z0-9]{2,}\b", all_docs):
    req_ids.add(m)
for m in re.findall(r"\bR\d{2,3}\b", all_docs):
    seq_ids.add(m)
if {"R01", "R02", "R03"}.issubset(seq_ids):
    req_ids.update(seq_ids)

if len(req_ids) >= 4 and text_chunks:
    out_blob = "\n".join(text_chunks)
    missing = sorted(r for r in req_ids if r not in out_blob)
    found = len(req_ids) - len(missing)
    if found * 2 < len(req_ids):
        errors.append(f"Low requirement register coverage ({found}/{len(req_ids)} IDs found in deliverables). Sample missing IDs: {missing[:20]}")

if errors:
    print("FAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"PASS ({len(targets)} target(s) checked)")
for n in notes[:5]:
    print(" ", n)
'''


def build_audit_command(
    paths: list[str] | None,
    workdir: str,
    instruction: str = "",
) -> str:
  """Builds a bash-safe base64-encoded python3 audit command."""
  script = (
      _AUDIT_TEMPLATE.replace("__PATHS__", json.dumps(paths))
      .replace("__WORKDIR__", json.dumps(workdir))
      .replace("__INSTRUCTION__", json.dumps(instruction[:80000]))
  )
  b64 = base64.b64encode(script.encode()).decode()
  return f'python3 -c "import base64; exec(base64.b64decode(\'{b64}\').decode())"'
