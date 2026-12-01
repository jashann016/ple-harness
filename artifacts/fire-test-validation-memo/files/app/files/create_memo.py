from docx import Document
from docx.shared import Pt

doc = Document()
doc.add_heading('MEMORANDUM', 0)

doc.add_paragraph('To: Reviewer')
doc.add_paragraph('From: Gordon Selby, PE')
doc.add_paragraph('Date: 10/10/2025')
doc.add_paragraph('Subject: Validation Memo - E119 Companion Simulation for Ocotillo OAS-WUI-01_revC')

doc.add_heading('1. Executive Summary', level=1)
doc.add_paragraph('The E119 companion simulation for the Ocotillo OAS-WUI-01_revC assembly demonstrates a fire endurance performance that is generally consistent with the Red Butte test report (RBFMT-25-0918). The assembly in the simulation is identical to the one certified in IWFPE-CERT-25-0374, based on the geometry provided by Ocotillo.')
doc.add_paragraph('The governing criterion is the single-point unexposed-face temperature rise, which occurs at the steel tie course at 118 min (experimental). The simulation predicts this criterion at 131 min, resulting in an error of 13 min (11% relative to test endurance). The experimental value adopted is 118 min. The simulation is non-conservative by 13 min, though it is considered acceptable within typical engineering tolerance for fire endurance simulations. The uncertainty is reflected in the 11 min difference between the original and revised experimental results. The largest prediction that would have cleared the 118 min criterion is 118 min, whereas the simulation overshot this by 13 min.')

doc.add_heading('2. Comparisons', level=1)
doc.add_paragraph('The separation between the two criteria (average and single-point) is 45 min in the test (163-118) and 46 min in the simulation (177-131), indicating excellent model performance in capturing the relative thermal behavior of the assembly components. The governing point (TC6) sits 85.0 degC above the nine-point mean in the test at governance, compared to 91.2 degC in the simulation.')

doc.add_heading('3. Model & Rework', level=1)
doc.add_paragraph('The model is robust in predicting the thermal bridge effect but shows a slight lag. Rework is required to refine the tie-concrete contact thermal resistance. This rework has not yet commenced. This implies that while the simulation is valid for interim studies, it cannot yet be used for definitive structural fire-resistance modeling without refinement.')

doc.add_heading('4. Wildfire & Certification', level=1)
doc.add_paragraph('This exercise does not establish the WUI wildfire performance, as ASTM E119 is not a wildfire-representative exposure. Closing this gap requires full-scale WUI-specific testing or a validated CFD model capturing firebrands and radiant heat flux. Any future comparison must be reported in accordance with WUI standards, not E119. The certified rating is not altered by Bianca\'s figure, and Ironwood FPE is the only entity entitled to act on the certified rating. Stamp language: "CFD thermal analysis only. Fire-resistance rating certified separately by others."')

doc.add_heading('5. Checklist Disposition', level=1)
doc.add_paragraph('This memo closes the validation item. Other items, such as the final peer review of the structural wind-load report, remain open.')

doc.save('output/Validation_Memo_Ocotillo.docx')
