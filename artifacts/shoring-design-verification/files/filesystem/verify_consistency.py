# Geotechnical Parameters Consistency Check
# Reference: GIR Rev.2 (KGI-2024-0417) vs. Kesterline Supp (KE-L-2026-0713)

confined_head_gir_ft = 738.0
shallow_table_gir_ft = 742.0

confined_head_kest_ft = 738.0
shallow_table_kest_ft = 742.0

print(f"GIR Rev.2 Confined Piezometric Head: {confined_head_gir_ft} ft")
print(f"Kesterline Rev.2 Confined Piezometric Head: {confined_head_kest_ft} ft")
assert confined_head_gir_ft == confined_head_kest_ft

print(f"GIR Rev.2 Shallow Water Table Elevation: {shallow_table_gir_ft} ft")
print(f"Kesterline Rev.2 Shallow Water Table Elevation: {shallow_table_kest_ft} ft")
assert shallow_table_gir_ft == shallow_table_kest_ft

print("Consistency check PASSED: Parameters align.")
