import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

# Set margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Title
title_p = doc.add_paragraph()
title_run = title_p.add_run("TECHNICAL MEMORANDUM — RESOLUTION BASIS SETTLEMENT")
title_run.bold = True
title_run.font.size = Pt(14)
title_run.font.color.rgb = RGBColor(31, 56, 100)
title_p.paragraph_format.space_after = Pt(4)

sub_p = doc.add_paragraph()
sub_run = sub_p.add_run("Project: CFDME-2025-041 (Ocotillo WUI Wildfire Analysis)\nDeliverable: Phase 1 Report rev B — Peer Review Resolution Note (Rev A)\nDate: October 9, 2025")
sub_run.font.size = Pt(10)
sub_run.font.color.rgb = RGBColor(89, 89, 89)
sub_p.paragraph_format.space_after = Pt(18)

# Add metadata block / table
meta_table = doc.add_table(rows=4, cols=2)
meta_table.style = "Light Shading"
data = [
    ("To", "Marguerite Falk, PE (Technical Director & Reviewing Engineer, AZ PE #42798)"),
    ("From", "Gordon Selby, PE (Principal Engineer, The CFD ME, AZ PE #48213)"),
    ("Subject", "Resolution of Peer-Review Checklist Item #4 (LES Resolution Basis)"),
    ("File Server Path", "/filesystem/Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx")
]
for i, (k, v) in enumerate(data):
    row = meta_table.rows[i]
    row.cells[0].text = k
    row.cells[1].text = v
    row.cells[0].paragraphs[0].runs[0].font.bold = True

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# Heading 1
h1 = doc.add_paragraph()
r = h1.add_run("1. Executive Summary & Purpose")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(31, 56, 100)

doc.add_paragraph("This technical note is prepared for Marguerite Falk, PE, in support of closing Peer-Review Checklist Item #4 for Project CFDME-2025-041 (Phase 1 Report rev B). All numerical evidence presented below is drawn directly from completed, verified simulation files currently resident on the project file server (/filesystem/Projects/CFDME-2025-041_Ocotillo_WUI/Case/verification/three_grid_study_outputs.txt and Report Appendix C). No new model runs are required or proposed.")

# Heading 2
h2 = doc.add_paragraph()
r = h2.add_run("2. Plume Resolution Index, Cell Size, and Length Scale")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(31, 56, 100)

doc.add_paragraph("The large-eddy simulation (LES) verification evidence supporting the reporting grid (fine mesh) establishes the following key parameters:")

bullets = [
    ("Fire Heat Release Rate (Q\u0307):", " 30.1 MW (total HRR across the 3.0 m wildfire front segment)."),
    ("Characteristic Plume Diameter (D*):", " 3.76 m, computed via the standard buoyancy-driven length scale definition:"),
    ("Representative Cell Size (dx):", " 0.5 m background cell size in the fine-grid domain (with two additional refinement levels in the fire-source zone)."),
    ("Plume Resolution Index (D*/dx):", " 7.52 (reported as 7.5)."),
    ("Required Band:", " The firm QA Verification Standard rev 3 \u00a75.1 mandates a required band of 5 to 10 for D*/dx.")
]

for title, desc in bullets:
    bp = doc.add_paragraph(style="List Bullet")
    r1 = bp.add_run(title)
    r1.bold = True
    bp.add_run(desc)

p_eq = doc.add_paragraph("D* = ( Q\u0307 / ( \u03c1_\u221e \u00b7 c_p \u00b7 T_\u221e \u00b7 \u221a(g) ) )^(2/5) = 3.76 m")
p_eq.style = "Normal"
p_eq.paragraph_format.left_indent = Inches(0.5)
p_eq.runs[0].font.italic = True

p_band = doc.add_paragraph("Conclusion: The plume resolution index of 7.5 squarely satisfies the firm acceptance band of 5 to 10.")
p_band.runs[0].bold = True

# Heading 3
h3 = doc.add_paragraph()
r = h3.add_run("3. Resolution Acceptance Basis & Reviewing Engineer Decision")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(31, 56, 100)

doc.add_paragraph("Under CFDME QA Verification Standard rev 3 \u00a75, large-eddy simulation resolution acceptance rests on satisfying either of two quantitative criteria (both are preferred and achieved here):")

b2 = [
    ("Criterion 1 (Plume Resolution Index):", " D*/dx = 7.5 lies within the mandatory [5, 10] range."),
    ("Criterion 2 (Pope Resolved-TKE Fraction):", " k_res / (k_res + k_sgs) = 84% on the plume centreline, exceeding the mandatory \u2265 80% threshold.")
]
for title, desc in b2:
    bp = doc.add_paragraph(style="List Bullet")
    r1 = bp.add_run(title)
    r1.bold = True
    bp.add_run(desc)

p_dec = doc.add_paragraph("Does this basis require a decision from Marguerite? No. Because both quantitative thresholds are fully satisfied by rigorous simulation data already computed and archived on the server, no subjective engineering waiver or policy decision is required from the Reviewing Engineer. Acceptance is strictly objective and mathematically verified.")
p_dec.runs[0].bold = True

# Heading 4
h4 = doc.add_paragraph()
r = h4.add_run("4. Resolved-Energy Probe Location & Site Ambient Conditions")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(31, 56, 100)

p_q1 = doc.add_paragraph("Was the resolved-energy figure taken inside the region the index describes?")
p_q1.runs[0].bold = True
doc.add_paragraph("Yes. The Pope resolved-TKE fraction (84%) was sampled on the plume centreline at z = 0.75 \u00b7 D* (2.82 m above the fire source top surface) over a statistically converged averaging window exceeding 20 puffing cycles (t = 40.0 s), exactly within the buoyancy-dominated core flow.")

p_q2 = doc.add_paragraph("Do the ambient values behind the plume length scale represent the site, and what do site conditions do to it?")
p_q2.runs[0].bold = True
doc.add_paragraph("The standard ambient values used in the report calculation (\u03c1_\u221e = 1.204 kg/m\u00b3, T_\u221e = 293.15 K) represent standard laboratory/sea-level conditions rather than the hot Sonoran Desert summer design envelope of Avra Valley (T_amb = 35\u201342\u00b0C, e.g., 40\u00b0C / 313.15 K). However, under the ideal gas law at constant atmospheric pressure (P = \u03c1 \u00b7 R \u00b7 T), the product \u03c1_\u221e \u00b7 T_\u221e remains constant (P / R). Consequently, substituting hot desert site conditions leaves the computed characteristic plume diameter D* (3.74\u20133.76 m) and plume resolution index (7.5) virtually invariant. Local site climatic extremes do not alter or degrade the resolution basis.")

# Heading 5
h5 = doc.add_paragraph()
r = h5.add_run("5. Peer-Review Status & Settlement Action")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = RGBColor(31, 56, 100)

p_stat = doc.add_paragraph("Can Item #4 close now? As currently formatted, No. Item #4 on the peer-review checklist remains [ ] OPEN because the Phase 1 Report rev B draft places the complete LES resolution narrative and parameters in Appendix C rather than in the body of Section 6 (Verification), violating QA Verification Standard rev 3 \u00a73 and \u00a76 (\"The Verification section shall not be an appendix pointer. Numerical values that support the verification claim shall appear in the body.\").")
p_stat.runs[0].bold = True

p_settle = doc.add_paragraph("What would settle it? An administrative and editorial text insertion in Section 6 (Verification) of CFDME-2025-041_Phase1_report_revB.docx migrating the full resolution summary (Q\u0307, D*, dx, D*/dx, and Pope resolved-TKE fraction) directly into the report body. Once this text migration is completed on the server, Checklist Item #4 can immediately be closed ([X]), allowing Marguerite to sign off on Phase 1 Report rev B.")
p_settle.runs[0].bold = True

doc.save("/filesystem/CFDME-2025-041_resolution_note_revA.docx")
print("Successfully generated /filesystem/CFDME-2025-041_resolution_note_revA.docx")
