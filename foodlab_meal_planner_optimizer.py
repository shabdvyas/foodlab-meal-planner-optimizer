# name, kcal, protein g, cost Rs
FOODS = [("Boiled eggs x2", 156, 13, 24), ("Greek yogurt", 120, 15, 55),
         ("Chicken breast 150g", 248, 46, 90), ("Paneer 100g", 265, 18, 70),
         ("Dal bowl", 230, 12, 35), ("Oats + milk", 320, 12, 40),
         ("Tuna sandwich", 360, 28, 110), ("Soya curry", 280, 26, 45),
         ("Peanut butter toast", 340, 13, 38), ("Whey shake", 130, 24, 65),
         ("Rice + rajma", 450, 14, 50), ("Sprout salad", 180, 11, 30),
         ("Grilled fish 150g", 220, 34, 140), ("Tofu stir-fry", 240, 20, 75)]

def best_menu(cal_limit):
    # dp[c] = (protein, chosen tuple) using exactly/at most c kcal (step 10)
    step = 10; cap = cal_limit // step
    dp = [(0, ())] * (cap + 1)
    for name, kcal, protein, cost in FOODS:
        w = kcal // step
        for c in range(cap, w - 1, -1):
            cand = (dp[c - w][0] + protein, dp[c - w][1] + (name,))
            if cand[0] > dp[c][0]:
                dp[c] = cand
    return max(dp, key=lambda x: x[0])

def totals(names):
    lookup = {f[0]: f for f in FOODS}
    kcal = sum(lookup[n][1] for n in names)
    protein = sum(lookup[n][2] for n in names)
    cost = sum(lookup[n][3] for n in names)
    return kcal, protein, cost

def main():
    for limit in (1400, 1800, 2200):
        protein, menu = best_menu(limit)
        kcal, protein, cost = totals(menu)
        print(f"Target <= {limit} kcal -> {kcal} kcal, {protein} g protein, Rs {cost} "
              f"({protein/cost*100:.1f} g protein per Rs 100)")
        for item in menu:
            print(f"   - {item}")
        print()
    print("DP guarantees the protein-optimal combination - greedy by ratio can miss it.")

if __name__ == "__main__":
    main()
