I have completed the review of **Item 051** on the Package A verification register regarding the Block C spread footings and the long-term settlement of the underlying compressible clay. 

The verification memorandum has been issued and saved to the exact requested path: [`Thelbridge_Verification_Memo_Item051_BlockC.docx`](file:///home/harness/agy-n2xvgobq/workspace/Thelbridge_Verification_Memo_Item051_BlockC.docx).

### Summary of Verification Findings & Disposition

- **Item Addressed:** Item 051 (Verification due 07/20/2026; assigned to Rahul Nimkar, Geotechnical Reviewer).
- **Documents Reviewed:** Kelbrook Geotechnical Investigation Report Rev.2 (KGI-2024-0417), Vantree Laboratory Consolidation Test Report ASTM D2435 (VMT-2025-0109-CON), Calloway Braddock Foundation Settlement Calculation CB-GEO-007, Design Basis Memorandum CB-DBM-001 Rev.2, Specification Section 31 20 00 Rev.3, Block C Settlement Monitoring Records (`SM-BLKC-2026-Rev14.xlsx`), Progress Meeting Minutes No. 26, and Owner Directive Email (Rachel Marlbeck, 07/06/2026).
- **Basis of Review:** Specification Section 31 20 00 Article 3.6 (Total settlement limit: **1.0 in maximum**; differential settlement limit: **0.5 in maximum** over 30 ft). Compressible CL clay stratum parameters (Stratum 2, thickness $H = 18\text{ ft}$, $C_c = 0.28$, $e_0 = 0.92$, $\sigma'_0 = 1,850\text{ psf}$, $\sigma'_p = 1,900\text{ psf}$, $\Delta\sigma = 900\text{ psf}$).
- **Engineering Working & Findings:**
  1. *Calculation Omission:* Review of Calloway Braddock Calculation CB-GEO-007 revealed that while immediate/elastic settlement was computed ($S_i \approx 0.90\text{ in}$ via Schmertmann's method), long-term primary consolidation settlement for the 18-ft CL clay layer was omitted ("Not computed. Serviceability taken from immediate settlement result on Sheet 3").
  2. *Independent Consolidation Calculation:* Using Terzaghi one-dimensional consolidation theory for normally-consolidated fine-grained soils:
     $$S_c = \frac{C_c \cdot H}{1 + e_0} \log_{10}\left(\frac{\sigma'_0 + \Delta\sigma}{\sigma'_0}\right) = \frac{0.28 \cdot 216\text{ in}}{1.92} \log_{10}\left(\frac{1850 + 900}{1850}\right) = 5.42\text{ inches}$$
  3. *Tolerance Breach:* The computed consolidation settlement of **5.42 inches** exceeds the allowable total settlement limit of **1.0 in** by 4.42 inches (a 442% overage), violating Specification Section 31 20 00 Article 3.6.
  4. *Monitoring Correlation:* Settlement monitoring data as of June 26, 2026 (Round 15) shows cumulative settlement at MP-7 of **0.61 inches**, with an accelerating rate over recent monitoring intervals, confirming active primary consolidation.
- **Disposition:** **NOT VERIFIED / REJECTED**.
- **Required Action & Responsible Party:** Calloway Braddock Structural Engineers, LLC (Gregory Nash, PE, EOR) must revise Calculation CB-GEO-007 to incorporate explicit primary consolidation settlement analysis for all Block C footings and submit a compliant foundation redesign (such as a rigid mat foundation or deep foundations) satisfying the 1.0 in total / 0.5 in differential settlement tolerances before any further structural loading or foundation construction proceeds.