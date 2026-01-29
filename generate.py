# generate_data.py

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()
Faker.seed(0)
random.seed(0)

# Generate Products
num_products = 1000
products = []
for i in range(1, num_products + 1):
    products.append({
        'Product_ID': f'P{i:04d}',
        'Product_Name': fake.word(),
        'Category': random.choice(['Electronics', 'Clothing', 'Grocery', 'Toys']),
        'Price': round(random.uniform(5, 500), 2)
    })
df_products = pd.DataFrame(products)
df_products.to_csv('Dim_Product.csv', index=False)
print("Generated Dim_Product.csv")

# Generate Stores
num_stores = 100
stores = []
for i in range(1, num_stores + 1):
    stores.append({
        'Store_ID': f'S{i:03d}',
        'Store_Name': fake.company(),
        'Location': fake.city()
    })
df_stores = pd.DataFrame(stores)
df_stores.to_csv('Dim_Store.csv', index=False)
print("Generated Dim_Store.csv")

# Generate Customers
num_customers = 500
customers = []
for i in range(1, num_customers + 1):
    customers.append({
        'Customer_ID': f'C{i:05d}',
        'Name': fake.name(),
        'Email': fake.email(),
        'Phone': fake.phone_number()
    })
df_customers = pd.DataFrame(customers)
df_customers.to_csv('Dim_Customer.csv', index=False)
print("Generated Dim_Customer.csv")

# Generate Suppliers
num_suppliers = 50
suppliers = []
for i in range(1, num_suppliers + 1):
    suppliers.append({
        'Supplier_ID': f'SUP{i:03d}',
        'Name': fake.company(),
        'Contact_Email': fake.company_email()
    })
df_suppliers = pd.DataFrame(suppliers)
df_suppliers.to_csv('Dim_Supplier.csv', index=False)
print("Generated Dim_Supplier.csv")

# Generate Date Dimension for 3 months
start_date = datetime(2024, 1, 1)
end_date = start_date + timedelta(days=90)
dates = []
current_date = start_date
date_key = 1
while current_date <= end_date:
    dates.append({
        'Date_Key': date_key,
        'Date': current_date.strftime('%Y-%m-%d'),
        'Day': current_date.day,
        'Month': current_date.month,
        'Quarter': (current_date.month - 1) // 3 + 1,
        'Year': current_date.year
    })
    current_date += timedelta(days=1)
    date_key += 1
df_dates = pd.DataFrame(dates)
df_dates.to_csv('Dim_Date.csv', index=False)
print("Generated Dim_Date.csv")

# Generate Sales Transactions
sales = []
for _ in range(5000):
    sale_date = start_date + timedelta(days=random.randint(0, 90))
    sales.append({
        'Date': sale_date.strftime('%Y-%m-%d'),
        'Product_ID': random.choice(df_products['Product_ID'].tolist()),
        'Store_ID': random.choice(df_stores['Store_ID'].tolist()),
        'Customer_ID': random.choice(df_customers['Customer_ID'].tolist()),
        'Sales_Amount': round(random.uniform(10, 500), 2),
        'Quantity_Sold': random.randint(1, 10)
    })
df_sales = pd.DataFrame(sales)
df_sales.to_csv('Fact_Sales.csv', index=False)
print("Generated Fact_Sales.csv")

# Generate Daily Inventory Snapshots
inventory = []
current_date = start_date
while current_date <= end_date:
    for store in df_stores['Store_ID'].tolist():
        for product in random.sample(df_products['Product_ID'].tolist(), 200):  # 200 random products per store daily
            inventory.append({
                'Date': current_date.strftime('%Y-%m-%d'),
                'Store_ID': store,
                'Product_ID': product,
                'Stock_Level': random.randint(0, 100)
            })
    current_date += timedelta(days=1)
df_inventory = pd.DataFrame(inventory)
df_inventory.to_csv('Fact_Inventory.csv', index=False)
print("Generated Fact_Inventory.csv")

# Generate Return Transactions
num_returns = 1000
return_reasons = ['Defective', 'Wrong Item', 'Not Satisfied', 'Changed Mind']
returns = []
for _ in range(num_returns):
    return_date = start_date + timedelta(days=random.randint(0, 90))
    returns.append({
        'Date': return_date.strftime('%Y-%m-%d'),
        'Product_ID': random.choice(df_products['Product_ID'].tolist()),
        'Store_ID': random.choice(df_stores['Store_ID'].tolist()),
        'Return_Reason': random.choice(return_reasons),
        'Return_Amount': round(random.uniform(5, 300), 2),
        'Quantity_Returned': random.randint(1, 5)
    })
df_returns = pd.DataFrame(returns)
df_returns.to_csv('Fact_Returns.csv', index=False)
print("Generated Fact_Returns.csv")

# Generate Return Reasons dimension
df_return_reasons = pd.DataFrame({
    'Return_Reason_Key': range(1, len(return_reasons) + 1),
    'Reason_Description': return_reasons
})
df_return_reasons.to_csv('Dim_Return_Reason.csv', index=False)
print("Generated Dim_Return_Reason.csv")

print("🎉 All data generated successfully!")
