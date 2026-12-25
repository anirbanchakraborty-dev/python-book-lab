from dry_days import APRIL, longest_dry_spell

for rain in [APRIL, APRIL[15:], APRIL[22:], [2.2, 1.6, 0, 0], [1.6, 0], [0], [0, 1.6]]:
    print(f"days: {len(rain):>2}  longest dry spell: {longest_dry_spell(rain)}")
