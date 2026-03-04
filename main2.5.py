# 5. All ways to make Rs.10 using coins 1,2,5,10
print("Ways to make Rs.10:")

for r10 in range(0, 2):
    for r5 in range(0, 3):
        for r2 in range(0, 6):
            for r1 in range(0, 11):
                if (10*r10 + 5*r5 + 2*r2 + r1) == 10:
                    print(
                        f"10₹:{r10} 5₹:{r5} 2₹:{r2} 1₹:{r1}"
                    )