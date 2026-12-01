# Signed Engineering Disposition & Technical Note (CFDME-2025-041)

The formal technical disposition report and engineering review for the Ocotillo WUI Wildfire case (**CFDME-2025-041**) has been successfully generated, formatted on firm letterhead, signed off by the Technical Director & Reviewing Engineer, and verified.

The deliverable is saved at the exact path requested:
- [`CFDME-2025-041_transient_solve_disposition_revA.docx`](file:///filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx)

---

### Summary of Engineering Disposition & Key Results

1. **Formal Disposition (Dated 10/10/2025)**
   - **Status**: **REJECTED** (Steady-Solve Attempt 3) / **AUTHORIZED** (Transient LES Run, Rev A).
   - **Reviewer**: Marguerite Falk, PE — Technical Director & Reviewing Engineer (Arizona PE #42798).

2. **Attempt 3 Residual Plateau & Plume Physics**
   - **Residual Plateau**: Iterations $400 - 800$ exhibited a persistent periodic plateau in velocity ($U_x$ initial residual band $3.00 \times 10^{-4}$ to $8.00 \times 10^{-4}$) and pressure ($p$ initial residual band $2.00 \times 10^{-5}$ to $3.00 \times 10^{-5}$). Loose under-relaxation ($U = 0.20\text{--}0.30$, $p = 0.20$, $h = 0.50$, $k/\epsilon = 0.40$) failed to damp oscillations.
   - **Theoretical Plume Frequency & Period**: Governed by the empirical Cetegen–Ahmed relationship (`CFDME_Modeling_Standards_Fire_rev4` §4):
     $$\mathbf{f = 1.5 \cdot D^{-1/2} = 0.87\text{ Hz}, \quad T = 1.15\text{ s}}$$
     for the $D = 3.00\text{ m}$ fire source.
   - **Observed Attempt 3 Behaviour**: Probe 0 ($x = 1.50\text{ m}$, $z = 8.00\text{ m}$) showed sustained oscillations at $T = \mathbf{1.15\text{ s}}$, with a peak-to-peak swing of $\mathbf{40.00\text{ K}}$ on temperature ($T$) and $\mathbf{2.40\text{ m/s}}$ on vertical velocity ($U_z$).
   - **Agreement Percentage**: **$0.00\%$ deviation** ($1.15\text{ s}$ simulated vs. $1.15\text{ s}$ theoretical; exact numerical match).

3. **Steady Solution Non-Existence & Standards Compliance**
   - **Steady Solution Existence**: **None exists**. Buoyant fire plumes are inherently unsteady, pulsating/shedding vortices. Forcing a steady solver (SIMPLE) onto an unsteady buoyant flow leads to convergence stalling in a physical limit cycle.
   - **Standards Compliance**: Mulshi's Attempt 3 violated `CFDME_Modeling_Standards_Fire_rev4` §3.6 (forbidden substitutions) and §4 by attempting a steady-state SIMPLE solver loop (`fireFoam` with outer SIMPLE loops, `stopAt endTime = 800` iterations, `deltaT = 1`).

4. **Authorized Transient LES Run & Time-Control Specification**
   - **Reference Dictionary**: Firm reference transient controlDict (`/filesystem/Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt`).
   - **Shortest End Time Allowed**: Minimum 20 puffing periods after initial transient clearance ($23.00\text{ s}$), authorized at $\mathbf{60.00\text{ s}}$ simulated physical time.
   - **Largest Write Interval Allowed**: $\mathbf{0.1000\text{ s}}$ (capturing $\ge 25$ samples per $1.15\text{ s}$ puffing period).
   - **Time-Control Comparison Table**:
     | Parameter / Control Entry | Mulshi Delivered (Attempt 3) | Authorized Transient Run (Rev A) |
     | :--- | :--- | :--- |
     | **Application / Solver** | `fireFoam` (steady SIMPLE loop) | `fireFoam` (transient LES) |
     | **startFrom** | `startTime` (0) | `latestTime` |
     | **stopAt** | `endTime` (800 iterations) | `endTime` (**$60.00\text{ s}$** simulated) |
     | **deltaT** | `1` (fixed pseudo-time) | **$0.001\text{ s}$** (adaptive, $\max\text{Co} = 0.90$) |
     | **adjustTimeStep** | `no` | `yes` ($\max\Delta T = 0.01\text{ s}$) |
     | **writeControl** | `timeStep` | `adjustableRunTime` |
     | **writeInterval** | `100` (iterations) | **$0.1000\text{ s}$** (simulated time) |
     | **writePrecision** | `6` | `8` |

   - **Mesh & Verification**: Fine grid (`OAS-WUI-01_revD`, $11,196,000$ cells, background $dx = 0.50\text{ m}$). LES resolution assessment passes ($D^*/dx = 7.52 \approx 7.5$ in band $5\text{--}10$; Pope resolved-TKE fraction $k_{\text{res}}/(k_{\text{res}} + k_{\text{sgs}}) = 0.84 = 84\% > 80\%$; `Mesh OK.`). Verification does *not* cover chemical kinetic rate uncertainties or thermocouple physical response.
   - **Carried Forward vs. Rebuilt**: Mesh geometry and topology (`OAS-WUI-01_revD.FCStd` / `polyMesh`) carry forward. Physics and time-control setup are completely rebuilt.
   - **Inlet Defining Settings**: `atmBoundaryLayerInletVelocity` with site roughness length $z_0$, reference height, and reference velocity from Avra Valley met data (`site_met_avra_valley_2015-2024.csv`), with matching self-consistent turbulence quantities ($k, \epsilon$).

5. **Solver Wall Clock & Cost Projections (Falk Basis)**
   - **Projection Basis**: Linear in simulated physical time; rate from run of record multiplied into required physical duration; excludes queue wait, staging, meshing, post-processing, and cloud-burst provisioning (M. Falk email dated 10/09/2025).
   - **Solver Wall Clock for One Case** ($60.00\text{ s}$ physical): $\mathbf{12\text{h } 30\text{ m } 00\text{ s}$ ($750.00$ minutes) on $64$ Cores (Borrego cluster / us-west-2).
   - **Solver Wall Clock for Full Matrix** ($6$ cases, SOW §3.1): $\mathbf{75\text{h } 00\text{ m } 00\text{ s}$ ($4,500.00$ minutes / $75.00$ hours).
   - **Feasibility & Margins**: The projection basis can be fully met under stated HPC allocation conditions. Adaptive time-stepping ($\max\text{Co} = 0.90$, $\max\Delta T = 0.01\text{ s}$) maintains numerical stability and bounds Courant numbers below unity across all $11.2\text{M}$ cells.
   - **Attempt 3 Consumption & Usability**: Consumed $\mathbf{6\text{h } 41\text{m } 00\text{ s}$ ($401.00$ minutes) of solver wall clock for 800 iterations ($\sim 53.47\%$ of one authorized case). **$0.00\%$ usable downstream** (stalled steady limit cycle cannot initialize transient LES).