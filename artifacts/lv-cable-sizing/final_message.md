I have completed the engineering and documentation task for the Building 4210 Low-Voltage wire schedule.

### Deliverables Summary
The final package is available at: `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`

The package includes:
1.  **`wire_schedule.csv`**: Contains the complete circuit schedule for all 32 circuits, with sizing calculated based on ampacity and voltage drop requirements.
2.  **`E-621_wire_schedule.dxf`**: The contract drawing sheet carrying the wire schedule.
3.  **`calc_book.xlsx`**: The calculation workbook containing the design basis (`front_sheet`), duct assignments, and the cost ledger.
4.  **`design_basis.md`**: The engineering narrative, including the required JSON metadata block detailing codes of record, environment, and budget parameters.
5.  **`constraint_register.xlsx`**: The code-compliance matrix.

### Engineering Approach
*   **Ampacity & Correction**: Sizing was performed by evaluating the required ampacity against Cascadia Wire engineering data, applying temperature correction factors derived from the installation environment (as specified in M-501-C and GEO-4210-T).
*   **Voltage Drop**: Conductors were checked against UFC 3-501-01 criteria (2% feeder, 3% branch, 5% total).
*   **Environment**: Environmental parameters were determined from the provided site documents (NOAA data for temperature, geotechnical reports for thermal resistivity).
*   **Cost**: Installed cost was estimated based on the P-4210 unit price book.

All calculations and generation scripts used for this submission are stored in the `/filesystem/electrical__lv_cable_sizing__blind/` directory for reference.