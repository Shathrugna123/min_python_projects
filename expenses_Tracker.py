
total_amount = int(input("Enter total amount: "))

remaining_amount = total_amount
allocations = []

while True:
    category = input("\nEnter category (or exit): ")

    if category.lower() == "exit":
        break

    try:
        amount = int(input("Enter amount: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if amount <= 0:
        print("Enter a positive amount.")
        continue

    if amount > remaining_amount:
        print("Insufficient funds!")
        continue

    # Store allocation
    allocation = {
        "category": category,
        "amount": amount
    }

    allocations.append(allocation)

    # Update remaining balance
    remaining_amount -= amount

    print("Allocation added successfully!")

# Percentage calculation
def each_percentage(amount, total_amount):
    return (amount / total_amount) * 100

# Display summary
print("\n========== BUDGET SUMMARY ==========")

for item in allocations:
    percentage = each_percentage(
        item["amount"], total_amount
    )

    print(
        item["category"],
        ": ₹", item["amount"],
        "|", round(percentage, 2), "%"
    )

# Remaining amount
remaining_percentage = each_percentage(
    remaining_amount, total_amount
)

print("------------------------------------")
print("Total Budget: ₹", total_amount)
print("Remaining: ₹", remaining_amount)
print("Remaining Percentage:", round(remaining_percentage, 2), "%")


import matplotlib.pyplot as plt

# Prepare chart data
categories = [item["category"] for item in allocations]
amounts = [item["amount"] for item in allocations]

# Include remaining amount
if remaining_amount > 0:
    categories.append("Remaining")
    amounts.append(remaining_amount)

# Generate pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    amounts,
    labels=categories,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Budget Allocation")
plt.axis("equal")

plt.show()