import pandas as pd

df = pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv", comment='#')

ambient = 21.0
avg_limit = 139.0
single_limit = 181.0

df['avg_rise'] = df['T_unexposed_avg_C'] - ambient
df['single_rise'] = df['T_unexposed_max_C'] - ambient

# Find when they cross the limit
avg_cross = df[df['avg_rise'] >= avg_limit]
single_cross = df[df['single_rise'] >= single_limit]

print("Average cross times:")
print(avg_cross[['time_min', 'avg_rise']])
print("\nSingle point cross times:")
print(single_cross[['time_min', 'single_rise']])
