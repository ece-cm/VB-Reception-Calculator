sk_list = []
pm_counts = []
mm_counts = []
neg_list = []

print("Enter values as: SK, %PM, %MM")
print("Type 'done' when finished\n")

while True:
    entry = input("Enter values: ")

    if entry.lower() == "done":
        break

    parts = entry.split(",")

    sk = int(parts[0].strip())
    pm_percent = float(parts[1].strip().replace("%", "")) / 100
    mm_percent = float(parts[2].strip().replace("%", "")) / 100

    pm = sk * pm_percent
    mm = sk * mm_percent
    neg = sk - (pm + mm)

    sk_list.append(sk)
    pm_counts.append(pm)
    mm_counts.append(mm)
    neg_list.append(neg)

# Totals
totalsk = sum(sk_list)
totalpm = sum(pm_counts)
totalmm = sum(mm_counts)
totalneg = sum(neg_list)

# Final weighted percentages
final_pm_percent = (totalpm / totalsk) * 100
final_mm_percent = (totalmm / totalsk) * 100

# Display
print("\nResults:")
print(f"Total SK: {totalsk}")
print(f"PM: %{round(final_pm_percent)}")
print(f"MM: %{round(final_mm_percent)}")
