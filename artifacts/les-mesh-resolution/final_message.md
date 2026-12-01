I have completed the technical note addressing Marguerite Falk's open peer-review resolution item for Project CFDME-2025-041 (Ocotillo WUI Wildfire Analysis).

The deliverable has been fully generated, verified, and saved to the exact requested path:
[`/filesystem/CFDME-2025-041_resolution_note_revA.docx`](file:///filesystem/CFDME-2025-041_resolution_note_revA.docx)

---

### Key Numerical Results & Resolution Summary

1. **Plume Resolution Index ($D^^*/dx$):**
   - Lands at **7.5** ($7.52$).
   - **Plume Length Scale ($D^*$):** **3.76 m**, computed from the fire heat release rate $Q_{\dot} = 30.1\text{ MW}$ (3.0 m wildfire front segment) under standard ambient density $\rho_\infty = 1.204\text{ kg/m}^3$, $c_p = 1005\text{ J/(kg}\cdot\text{K)}$, and absolute temperature $T_\infty = 293.15\text{ K}$.
   - **Representative Cell Size ($dx$):** **0.5 m** background cell size in the fine-grid domain.
   - **Acceptance Band:** The required firm band of **5 to 10** per QA Verification Standard rev 3 §5.1 is **fully met**.

2. **Resolution Acceptance Basis & Reviewing Engineer Decision:**
   - **Acceptance Basis:** Rests on satisfying **both** quantitative criteria under CFDME QA Verification Standard rev 3 §5:
     1. Plume resolution index $D^*/dx = 7.5 \in [5, 10]$ (Criterion 5.1).
     2. Pope resolved-TKE fraction $k_{\text{res}} / (k_{\text{res}} + k_{\text{sgs}}) = 84\%$ on the plume centreline, exceeding the mandatory $\ge 80\%$ threshold (Criterion 5.2).
   - **Decision Needed from Marguerite?** **None.** Because both quantitative thresholds are fully satisfied by rigorous simulation data already computed and archived on the server (`three_grid_study_outputs.txt`), no subjective engineering waiver or policy decision is required from the Reviewing Engineer. Acceptance is strictly objective and mathematically verified.

3. **Resolved-Energy Probe Location & Site Conditions:**
   - **Probe Location:** Yes, the resolved-energy figure ($84\%$ resolved TKE) was sampled squarely *inside* the buoyancy-dominated core flow—specifically on the plume centreline at $z = 0.75 D^*$ ($2.82\text{ m}$ above the fire source top surface) over a statistically converged averaging window exceeding 20 puffing cycles ($t = 40.0\text{ s}$).
   - **Ambient Values Representation:** The standard ambient values ($\rho_\infty = 1.204\text{ kg/m}^3$, $T_\infty = 293.15\text{ K}$) used in the report calculation represent standard laboratory/sea-level conditions rather than the hot Sonoran Desert summer design envelope of Avra Valley ($T_{\text{amb}} = 35\text{--}42^\circ\text{C}$, e.g., $40^\circ\text{C} / 313.15\text{ K}$).
   - **Site Conditions Impact:** Under the ideal gas law at constant atmospheric pressure ($P = \rho R T$), the product $\rho_\infty T_\infty$ remains constant ($P/R$). Consequently, substituting hot desert site conditions leaves the computed characteristic plume diameter $D^*$ ($3.74\text{--}3.76\text{ m}$) and plume resolution index ($7.5$) **virtually invariant**. Local site climatic extremes do not alter or degrade the resolution basis.

4. **Peer-Review Status & Settlement Action:**
   - **Can Item #4 Close Now?** **As currently formatted, No.** Item #4 on the peer-review checklist (`CFDME-2025-041_peer_review_checklist.docx`) remains `[ ] OPEN` because the Phase 1 Report rev B draft places the complete LES resolution narrative and parameters in **Appendix C** rather than in the body of **Section 6 (Verification)**, violating QA Verification Standard rev 3 §3 and §6 ("*The Verification section shall not be an appendix pointer. Numerical values that support the verification claim shall appear in the body.*").
   - **What Would Settle It?** An administrative and editorial text insertion in Section 6 (Verification) of [`CFDME-2025-041_Phase1_report_revB.docx`](file:///filesystem/Projects/CFDME-2025-041_Ocotillo_WUI/Reports/CFDME-2025-041_Phase1_report_revB.docx) migrating the full resolution summary ($Q_{\dot}$, $D^*$, $dx$, $D^*/dx$, and Pope resolved-TKE fraction) directly into the report body. Once this text migration is completed on the file server, Checklist Item #4 can immediately be closed (`[X]`), allowing Marguerite to sign off on Phase 1 Report rev B.