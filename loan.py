import json

# データ読み込み
with open("banks.json", "r", encoding="utf-8") as f:
    banks = json.load(f)

# ローン計算
def calc_monthly_payment(principal, annual_rate, years):
    r = annual_rate / 100 / 12
    n = years * 12
    return principal * (r * (1 + r)**n) / ((1 + r)**n - 1)

# 評価関数
def evaluate(bank, principal, years):
    monthly = calc_monthly_payment(principal, bank["rate"], years)
    total = monthly * years * 12

    # 手数料
    fee_cost = principal * (bank["fee"] / 100)
    total += fee_cost

    return {
        "name": bank["name"],
        "monthly": monthly,
        "total": total,
        "rate": bank["rate"],
        "insurance": bank["insurance"]
    }

# ★ここが追加ポイント
def main():
    principal = 3000 * 10000
    years = 35

    results = []

    for bank in banks:
        results.append(evaluate(bank, principal, years))

    ranked = sorted(results, key=lambda x: x["total"])

    print("=== ローン比較 ===")
    for r in ranked:
        print(f"{r['name']}（{r['rate']}%）")
        print(f" 月額: {int(r['monthly']):,}円")
        print(f" 総額: {int(r['total']):,}円")
        print(f" 保険: {r['insurance']}")
        print("-" * 30)

# ★これで実行
if __name__ == "__main__":
    main()
    