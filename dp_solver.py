def solve_smart_budget(budget, items):
    n = len(items)

    dp = []
    for i in range(n + 1):
        row = []
        for w in range(budget + 1):
            row.append(0)
        dp.append(row)

    # 2. ملء الجدول سطر بسطر باستخدام معادلة 0/1 Knapsack
    for i in range(1, n + 1):
        current_item = items[i - 1]
        cost = current_item["cost"]
        priority = current_item["priority"]

        for w in range(1, budget + 1):
            if cost <= w:
                # نقارن بين: نسيب المنتج vs نشتريه
                leave_item = dp[i - 1][w]
                take_item = priority + dp[i - 1][w - cost]
                dp[i][w] = max(leave_item, take_item)
            else:
                # سعر المنتج أكبر من الميزانية المتاحة حالياً
                dp[i][w] = dp[i - 1][w]

    # 3. استرجاع المنتجات اللي اخترناها (Backtracking)
    selected_items = []
    w = budget
    total_cost = 0

    for i in range(n, 0, -1):
        # لو الرقم اتغير عن الصف اللي فوقه، يبقى المنتج ده اتشترى
        if dp[i][w] != dp[i - 1][w]:
            chosen_item = items[i - 1]
            selected_items.append(chosen_item)
            total_cost = total_cost + chosen_item["cost"]
            w = w - chosen_item["cost"]

    selected_items.reverse()
    max_priority = dp[n][budget]

    return max_priority, total_cost, selected_items, dp


# جزء التجربة المباشرة في الـ Terminal
if __name__ == "__main__":
    budget = 1000
    items = [
        {"name": "Laptop Stand", "cost": 300, "priority": 80},
        {"name": "Mechanical Keyboard", "cost": 700, "priority": 95},
        {"name": "Wireless Mouse", "cost": 250, "priority": 60},
        {"name": "USB-C Hub", "cost": 400, "priority": 75},
    ]

    max_p, spent, chosen, dp_table = solve_smart_budget(budget, items)

    print("Max Priority:", max_p)
    print("Total Cost:", spent)
    print("Selected Items:")
    for item in chosen:
        print("-", item["name"], "| Cost:", item["cost"], "| Priority:", item["priority"])
