I have completed the structural roof deck design for Building A of the DC-2 Helena Data Centre and generated all required deliverables into `output/submission.zip`.

### Summary of Deliverables
1. **`deck_design.xlsx`**: Contains all 6 required sheets (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`) formatted precisely to project templates. Evaluated for gravity (dead + live + snow/drift loads), uplift (components & cladding wind pressures), and in-plane diaphragm shear across all design scenarios (`S01` to `S10`).
2. **`roof_deck_plan.dxf`**: Prepared in project grid coordinates (feet) with zones on layer `S-DECK-ZONE`, labels on layer `S-DECK-TEXT`, framing on layer `S-FRAMING`, and framed roof openings on layer `S-OPENING`.
3. **`constraint_register.xlsx`**: Detailed constraint register (`Register` sheet) citing governing clauses, documents, numerical values, and application scope.
4. **`design_basis.md`**: Comprehensive narrative detailing conflict resolution between 2D drawings and IFC models, snow and seismic bases, diaphragm analysis, and zoning/procurement decisions.
5. **`output/submission.zip`**: Contains all four deliverable files at its root and has passed all verification checks (`verify_deliverables` confirmed **PASS**).

### Key Results & Assumptions
- **Snow Basis**: Ground snow load $p_g = 63$ psf (Risk Category II basis) established by site-specific case study `SNOW-2026-014`, with $I_s = 1.10$, $C_e = 0.90$, $C_t = 1.00$, resulting in flat roof snow load $p_f = 43.66$ psf.
- **Seismic & Wind Basis**: Risk Category III ($I_e = 1.25$, $R = 3.25$, $S_{DS} = 0.44$), effective seismic weight $W_{seismic} = 26.732$ psf, diaphragm design force $F_{px} = 191.41$ kips, and wind forces $118$ kip (X) / $152$ kip (Y).
- **Procurement & Constructability**: 16-gage deck was excluded due to its 14-week lead time exceeding the 9-week project allowance. 18-gage and 20-gage ex-stock products were utilised with optimized zoning, support fastener patterns, and sidelap connectors to minimize installed cost while respecting all structural and detailing limits.