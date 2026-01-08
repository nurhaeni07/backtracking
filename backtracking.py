def knapsack_01(weights, values, capacity):
    n = len(weights)

    # Tabel Dynamic Programming
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Pengisian tabel DP
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    values[i - 1] + dp[i - 1][w - weights[i - 1]]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtracking untuk menentukan item terpilih
    selected_items = []
    total_weight = 0
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i)
            total_weight += weights[i - 1]
            w -= weights[i - 1]

    selected_items.reverse()

    return dp[n][capacity], selected_items, total_weight


# ===== DATA MENU BALITA (15 ITEM) =====
weights = [120, 180, 160, 220, 210, 140, 200, 130, 150, 90,
           170, 190, 80, 100, 70]   # Kalori
values = [30, 45, 40, 55, 58, 35, 50, 32, 38, 28,
          48, 52, 25, 27, 22]       # Nilai gizi

capacity = 800  # Batas kalori harian balita

# Menjalankan algoritma
max_value, selected_items, total_weight = knapsack_01(weights, values, capacity)

# Output
print("Nilai maksimum :", max_value)
print("Item terpilih  :", selected_items)
print("Total berat   :", total_weight)
