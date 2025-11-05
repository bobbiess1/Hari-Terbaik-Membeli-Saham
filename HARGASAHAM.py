hari_bagus = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
harga_saham = [10000, 12000, 9000, 15000, 20000, 18000, 22000]

max_profit = 0
best_buy_day = ""
best_sell_day = ""

for i in range(len(hari_bagus)):
    for j in range(i + 1, len(hari_bagus)):
        profit = harga_saham[j] - harga_saham[i]
        if profit > max_profit:
            max_profit = profit
            best_buy_day = hari_bagus[i]
            best_sell_day = hari_bagus[j]

print(f"Hari terbaik untuk membeli: {best_buy_day}")
print(f"Hari terbaik untuk menjual: {best_sell_day}")
print(f"Keuntungan maksimum: {max_profit}")


