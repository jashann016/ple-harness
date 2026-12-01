# Engineering Delivery Summary — Building B Lateral Load Path

I have successfully completed the analysis, design, and packaging for the lateral load path of **Building B** at the Continental Divide Data Center in Lewis and Clark County, Montana. The final deliverables have been generated, packaged into `output/submission.zip`, and verified successfully (`PASS`).

## Deliverable Summary

All files are packaged in [submission.zip](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip) (flat archive with no enclosing folder):

| File | Description |
|---|---|
| [`design_record.json`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/design_record.json) | Machine-readable structural design parameters, as-built pier properties, deck attachment zones, collector lines, wall line connections, and reported seismic design forces. |
| [`diaphragm_plan.dxf`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/diaphragm_plan.dxf) | Roof plan drawings showing E-W and N-S loading, distributed diaphragm forces $w_{px}$ in plf, unit shear zones, wall forces $F_x$, chords/collectors/drag struts, deck zone boundaries, revision block, and LRFD statement on required layers (`DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`). |
| [`seismic_calculations.xlsx`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/seismic_calculations.xlsx) | Comprehensive calculation package with sheets `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, and `CHORD_FORCES`. |
| [`constraint_register.xlsx`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/constraint_register.xlsx) | Complete register of governing hard and soft requirements applied, citing documents, clauses, values, and items bound. |
| [`design_basis.md`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/design_basis.md) | Design narrative covering SFRS selection rationale, conflict resolutions (geotech report supersession and as-built erected geometry), governing checks on each wall line, rejected alternatives, and installed cost compliance. |

---

## Key Engineering Results & Parameters

- **Building Geometry & Occupancy**: 240 ft $\times$ 90 ft footprint, 28 ft roof height. Risk Category III ($I_e = 1.25$) due to the 911 emergency communications tenant.
- **Seismic Ground Motion (Site Class D)**: $S_{ds} = 0.44\text{ g}$, $S_{d1} = 0.24\text{ g}$, Seismic Design Category D, USGS Site Class D ($V_{s,100} = 905\text{ ft/s}$ per [`GEO-2026-071`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/project/20_geotech/GEO-2026-071_Geotechnical_Building_B.pdf)).
- **Seismic Force-Resisting System**: **Intermediate Precast Concrete Shear Walls** ($R = 4.0$, $\Omega_0 = 2.0$ adjusted for flexible diaphragm, $C_d = 4.0$), providing the optimal balance of ductility, connection reliability, and capital cost.
- **Effective Seismic Weight ($W$)**: $1,327.2\text{ kips}$ (comprising roof dead load, tributary precast wall panels, and Phase 1 RTUs).
- **Base Shear ($V$)**: $171.88\text{ kips}$ ($C_s = 0.1375$).
- **Analysis Protocol (`DAP-2`)**: Enforced the envelope of flexible, rigid, and semi-rigid behaviors accounting for roof openings (60 ft $\times$ 40 ft mechanical well and 80 ft $\times$ 20 ft skylight band) and as-built erected geometry ([`RFI-041`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/project/00_admin/RFI-041_Dock_Opening_As_Built.docx) and [`ERL-2026-08`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/project/60_shop/ERL-2026-08.csv)).
- **Installed Cost**: Total delegated lateral scope cost is **$148,500**, fully satisfying the project capital cap in [`PROC-114`](file:///filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/project/70_procurement/PROC-114_Lateral_Scope_Cost_Plan_REV2.xlsx).