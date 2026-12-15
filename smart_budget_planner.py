import streamlit as st
import pandas as pd

def solve_smart_budget(budget, items):
    n = len(items)
    dp = []
    for i in range(n + 1):
        row = []
        for w in range(budget + 1):
            row.append(0)
        dp.append(row)

    for i in range(1, n + 1):
        current_item = items[i - 1]
        cost = current_item["cost"]
        priority = current_item["priority"]

        for w in range(1, budget + 1):
            if cost <= w:
                leave_item = dp[i - 1][w]
                take_item = priority + dp[i - 1][w - cost]
                dp[i][w] = max(leave_item, take_item)
            else:
                dp[i][w] = dp[i - 1][w]

    selected_items = []
    w = budget
    total_cost = 0

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_item = items[i - 1]
            selected_items.append(chosen_item)
            total_cost = total_cost + chosen_item["cost"]
            w = w - chosen_item["cost"]

    selected_items.reverse()
    max_priority = dp[n][budget]

    return max_priority, total_cost, selected_items, dp

#################################  Streamlit GUI ######################################

st.set_page_config(
    page_title="Smart Budget Planner (0/1 Knapsack)",
    page_icon="💰",
    layout="wide",
)

st.title("💰 Smart Budget Planner")
st.caption("Dynamic Programming Practical Exam Project — 0/1 Knapsack Optimization")

if "products" not in st.session_state:
    st.session_state["products"] = [
        {"name": "Laptop Stand", "cost": 300, "priority": 80},
        {"name": "Mechanical Keyboard", "cost": 700, "priority": 95},
        {"name": "Wireless Mouse", "cost": 250, "priority": 60},
        {"name": "USB-C Hub", "cost": 400, "priority": 75},
        {"name": "Desk Lamp", "cost": 200, "priority": 45},
    ]

# Sidebar: Budget & Adding New Items
with st.sidebar:
    st.header("⚙️ Configuration")
    budget = st.number_input(
        "Total Available Budget (W)",
        min_value=1,
        max_value=50000,
        value=1000,
        step=50,
    )

    st.divider()
    st.subheader("➕ Add New Product")
    with st.form("add_item_form", clear_on_submit=True):
        new_name = st.text_input("Product Name", placeholder="e.g., External SSD")
        new_cost = st.number_input("Cost (Price)", min_value=1, value=350, step=10)
        new_priority = st.number_input("Priority / Value (1-100)", min_value=1, max_value=1000, value=70, step=5)
        submitted = st.form_submit_button("Add to List", use_container_width=True)

        if submitted:
            if new_name.strip():
                st.session_state["products"].append(
                    {"name": new_name.strip(), "cost": int(new_cost), "priority": int(new_priority)}
                )
                st.rerun()
            else:
                st.warning("Please enter a product name.")

    if st.button("🗑️ Clear All Items", use_container_width=True):
        st.session_state["products"] = []
        st.rerun()

# Main Area: Editable Items Table
st.subheader("1. Candidate Products List")
st.write("You can edit costs/priorities directly in the table or add/remove rows:")

edited_df = st.data_editor(
    pd.DataFrame(st.session_state["products"], columns=["name", "cost", "priority"]),
    num_rows="dynamic",
    use_container_width=True,
    column_config={
        "name": st.column_config.TextColumn("Product Name", required=True),
        "cost": st.column_config.NumberColumn("Cost (w_i)", min_value=1, step=1, required=True),
        "priority": st.column_config.NumberColumn("Priority (v_i)", min_value=1, step=1, required=True),
    },
)

# Sync edited table back to session state
valid_items = []
if not edited_df.empty:
    clean_df = edited_df.dropna(subset=["name", "cost", "priority"])
    for _, row in clean_df.iterrows():
        if str(row["name"]).strip():
            valid_items.append(
                {
                    "name": str(row["name"]).strip(),
                    "cost": int(row["cost"]),
                    "priority": int(row["priority"]),
                }
            )
st.session_state["products"] = valid_items

st.divider()

# Run Optimization
if st.button("🚀 Optimize Budget (Run DP)", type="primary"):
    if not st.session_state["products"]:
        st.error("Please add at least one product before running the optimizer.")
    else:
        max_priority, total_cost, selected_items, dp_table = solve_smart_budget(
            int(budget), st.session_state["products"]
        )

        st.subheader("2. Optimization Results")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Max Priority Achieved", f"{max_priority}")
        col2.metric("Total Cost Spent", f"{total_cost} / {budget}")
        col3.metric("Remaining Budget", f"{budget - total_cost}")
        col4.metric("Items Selected", f"{len(selected_items)} / {len(st.session_state['products'])}")

        if selected_items:
            st.success("✅ Optimal Combination Selected:")
            res_df = pd.DataFrame(selected_items)
            res_df.index = range(1, len(res_df) + 1)
            st.table(res_df)
        else:
            st.warning("No items fit within the specified budget.")

        with st.expander("📊 View Dynamic Programming Table (dp[i][w]) & Complexity"):
            st.markdown(
                f"""
                - **Algorithm:** Bottom-Up 0/1 Knapsack Dynamic Programming
                - **Time Complexity:** $O(N \times W) = O({len(st.session_state['products'])} \times {budget}) = {len(st.session_state['products']) * budget}$ operations
                - **Space Complexity:** $O(N \times W)$ for full table & backtracking
                """
            )
            if budget <= 2000:
                row_labels = ["0 (Base Case)"] + [
                    f"{i+1}. {item['name']} (c={item['cost']}, p={item['priority']})"
                    for i, item in enumerate(st.session_state["products"])
                ]
                col_labels = [f"w={w}" for w in range(budget + 1)]
                dp_df = pd.DataFrame(dp_table, index=row_labels, columns=col_labels)
                st.dataframe(dp_df, use_container_width=True)
            else:
                st.info("DP table preview is hidden for budgets > 2000 to keep the UI fast.")

"""for run write streamlit run smart_budget_planner.py """



###############################  Terminal Mode ###############################
# if __name__ == "__main__":
#     budget = 1000
#     items = [
#         {"name": "Laptop Stand", "cost": 300, "priority": 80},
#         {"name": "Mechanical Keyboard", "cost": 700, "priority": 95},
#         {"name": "Wireless Mouse", "cost": 250, "priority": 60},
#         {"name": "USB-C Hub", "cost": 400, "priority": 75},
#     ]
#
#     max_p, spent, chosen, dp_table = solve_smart_budget(budget, items)
#
#     print("Max Priority:", max_p)
#     print("Total Cost:", spent)
#     print("Selected Items:")
#     for item in chosen:
#         print("-", item["name"], "| Cost:", item["cost"], "| Priority:", item["priority"])
