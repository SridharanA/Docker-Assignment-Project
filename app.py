import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Create DataFrames
customers = pd.DataFrame({
    'customer_id': [1, 2, 3, 4, 5],
    'customer_name': ['Alice', 'Bob', 'Vishal', 'Ganesh', 'Waseef Ahmed'],
    'country': ['USA', 'Europe', 'India', 'India', 'UAE']
})

products = pd.DataFrame({
    'product_id': [1001, 1002, 1003, 1004, 1005],
    'product_name': ['Tooth Paste', 'Laptop', 'Mouse', 'Knife', 'Towel'],
    'category': ['Daily Usage', 'Electronics', 'Electronics', 'Kitchen Acessory', 'Clothes'],
    'price': [40, 50000, 600, 250, 80]
})

orders = pd.DataFrame({
    'order_id': [101, 102, 103, 104, 105],
    'customer_id': [5, 3, 4, 4, 1],
    'product_id': [1004, 1001, 1002, 1003, 1001],
    'quantity': [3, 2, 1, 1, 3],
    'order_date': [datetime.now() - timedelta(i*10) for i in range(5)]
})

# Transformation
orders['total_amount'] = orders['quantity'] * orders['product_id'].map(products.set_index('product_id')['price'])

# Join with customers
orders_with_customers = pd.merge(orders, customers, on='customer_id', how='left')
orders_with_customers = pd.merge(orders_with_customers, products[['product_id','product_name','category']], on='product_id', how='left')

# Streamlit App
st.title("Order Data Dashboard")

# st.header("Customers Data")
# st.dataframe(customers)

# st.header("Products Data")
# st.dataframe(products)

# st.header("Orders Data")
# st.dataframe(orders)

st.header("Orders with Customer Details")
st.dataframe(orders_with_customers)

# Plot 1: Total amount by customer
st.subheader("Total Amount Spent by Customer")
total_by_customer = orders_with_customers.groupby('customer_name')['total_amount'].sum().reset_index()
fig1, ax1 = plt.subplots()
sns.barplot(data=total_by_customer, x='customer_name', y='total_amount', ax=ax1)
ax1.set_ylabel("Total Amount")
ax1.set_xlabel("Customer")
st.pyplot(fig1)

# Plot 2: Orders count by product category
st.subheader("Number of Orders by Product Category")
orders_count_cat = orders_with_customers.groupby('category')['order_id'].count().reset_index(name='order_count')
fig2, ax2 = plt.subplots()
sns.barplot(data=orders_count_cat, x='category', y='order_count', ax=ax2)
ax2.set_ylabel("Number of Orders")
ax2.set_xlabel("Product Category")
st.pyplot(fig2)

# Plot 3: Scatter plot of quantity vs total_amount
st.subheader("Quantity vs Total Amount")
fig3, ax3 = plt.subplots()
sns.scatterplot(data=orders_with_customers, x='quantity', y='total_amount', hue='category', ax=ax3, s=100)
ax3.set_xlabel("Quantity")
ax3.set_ylabel("Total Amount")
st.pyplot(fig3)
