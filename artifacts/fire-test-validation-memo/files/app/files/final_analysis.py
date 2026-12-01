import pandas as pd
import numpy as np

# Data
# Test data from RBFMT-25-0918
test_single_point_endurance_min = 118
test_avg_endurance_min = 163
# Simulation data (from E119_companion_sim_results.csv)
# Single-point criterion 181C rise.
# Average criterion 139C rise.
# Ambient 21C.
ambient_C = 21.0
sim_data = pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv", comment='#')
sim_data['avg_rise'] = sim_data['T_unexposed_avg_C'] - ambient_C
sim_data['single_rise'] = sim_data['T_unexposed_max_C'] - ambient_C

# Find sim endurances
sim_single_point_endurance_min = sim_data[sim_data['single_rise'] >= 181.0]['time_min'].iloc[0]
sim_avg_endurance_min = sim_data[sim_data['avg_rise'] >= 139.0]['time_min'].iloc[0]

print(f"Test Single-Point Endurance: {test_single_point_endurance_min} min")
print(f"Sim Single-Point Endurance: {sim_single_point_endurance_min} min")
print(f"Test Average Endurance: {test_avg_endurance_min} min")
print(f"Sim Average Endurance: {sim_avg_endurance_min} min")

# Bianca's revised value
bianca_revised_endurance_min = 129

# Comparisons
# 1. Comparison of minutes separating the two criteria in test vs run
test_separation = test_avg_endurance_min - test_single_point_endurance_min
sim_separation = sim_avg_endurance_min - sim_single_point_endurance_min

print(f"Test separation: {test_separation} min")
print(f"Sim separation: {sim_separation} min")

# 2. Comparison of governing point above 9-point mean at governance
# At governance (test: 118 min, sim: 131 min based on my analysis of sim, wait - the sim governance is at 131 min?)
# Wait, my previous analysis said sim single-point reached at 131 min.
# Sim average at 131 min:
sim_avg_at_sim_governance = sim_data[sim_data['time_min'] == sim_single_point_endurance_min]['avg_rise'].iloc[0]
sim_single_at_sim_governance = sim_data[sim_data['time_min'] == sim_single_point_endurance_min]['single_rise'].iloc[0]

print(f"Sim governing point above mean at sim governance: {sim_single_at_sim_governance - sim_avg_at_sim_governance:.1f} degC")

# Test data does not give all TC values, only says TC6 was 181C rise and mean was ~96C.
test_avg_at_test_governance = 96.0
test_single_at_test_governance = 181.0
print(f"Test governing point above mean at test governance: {test_single_at_test_governance - test_avg_at_test_governance:.1f} degC")

# 3. Largest prediction that would have cleared the criterion.
# If the criterion is 181C.
# The sim is conservative if it predicts sooner (lower time).
# Actually, if the simulation reached 181C rise at 131 min, it predicts a "longer" endurance than the test (118 min).
# The question is "the largest prediction that would have cleared the criterion".
# This sounds like: what is the maximum endurance time the simulation could have predicted while still being "safe" or "clearing" the criterion?
# This is ambiguous. Maybe it means what's the largest *temperature* prediction that would have meant the endurance was at least 118 min?
