from docx import Document

doc = Document("Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_interim_summary_draft.docx")
for para in doc.paragraphs:
    print(para.text)
