import pandas as pd

CSV_PATH = "results.csv"
df = pd.read_csv(CSV_PATH)

print(f"Pozicijas: {len(df)}")

mm_nodes_mean = df["mm_nodes"].mean()
ab_nodes_mean = df["ab_nodes"].mean()
mm_nodes_median = df["mm_nodes"].median()
ab_nodes_median = df["ab_nodes"].median()

mm_time_mean = df["mm_time_ms"].mean()
ab_time_mean = df["ab_time_ms"].mean()
mm_time_median = df["mm_time_ms"].median()
ab_time_median = df["ab_time_ms"].median()

mm_match_rate = df["mm_matches_sf"].mean()
ab_match_rate = df["ab_matches_sf"].mean()

mm_loss_mean = df["mm_loss_cp"].dropna().mean()
ab_loss_mean = df["ab_loss_cp"].dropna().mean()
mm_loss_median = df["mm_loss_cp"].dropna().median()
ab_loss_median = df["ab_loss_cp"].dropna().median()

speedup_nodes_mean = (df["mm_nodes"] / df["ab_nodes"]).mean()
speedup_time_mean = (df["mm_time_ms"] / df["ab_time_ms"]).replace([float("inf")], pd.NA).dropna().mean()

print("\n--- Mezglu skaits ---")
print(f"Minimax:     mean={mm_nodes_mean:.1f}, median={mm_nodes_median}")
print(f"Alpha-beta:  mean={ab_nodes_mean:.1f}, median={ab_nodes_median}")

print("\n--- Laiks (ms) ---")
print(f"Minimax:     mean={mm_time_mean:.1f}, median={mm_time_median}")
print(f"Alpha-beta:  mean={ab_time_mean:.1f}, median={ab_time_median}")

print("\n--- Sakritība ar Stockfish ---")
print(f"Minimax:    {mm_match_rate*100:.1f}%")
print(f"Alpha-beta: {ab_match_rate*100:.1f}%")

print("\n--- Centipawn loss ---")
print(f"Minimax:     mean={mm_loss_mean:.1f}, median={mm_loss_median}")
print(f"Alpha-beta:  mean={ab_loss_mean:.1f}, median={ab_loss_median}")

print("\n--- Paatrinašāna alpha-beta ---")
print(f"По узлам:   {speedup_nodes_mean:.2f}×")
print(f"По времени:{speedup_time_mean:.2f}×")
