import numpy as np

sales = np.array([[2000, 3000, 2500, 4000],
                  [1500, 2200, 2100, 3000],
                  [1800, 2600, 2400, 3500]])

# Total sales per product
total_sales = np.sum(sales, axis=1)

# Highest sale value
max_sale = np.max(sales)

# Convert to single row
single_row = sales.reshape(1, -1)

print("Total Sales:", total_sales)
print("Highest Sale:", max_sale)
print("Single Row:\n", single_row)