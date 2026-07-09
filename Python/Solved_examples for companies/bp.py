# # Second highest salary for each department
# # Data - Emp_Id Dept Salary

# with Second_highest_sal as
# (Select EmpID,
# Dept,
# Salary,
# dense_rank() over(
# partition by department order by salary desc) as Salary_rank)

# Select EmpID, Dept, Salary_rank
# from Second_highest_sal where 
# Salary_rank = 2


# You have a sales table with columns 
# (order_id, customer_id, order_date, sales_amount). 
# Write a query to get monthly sales trend per customer.


# # Find monthly sales trend per customer

# # Order_id Customer_id order_date, sales_amount

# # 2024 march  x sales
# # 2024 jan y sales
# # 2024 feb y sales

# # partion by year


# Select Order_id, Customer_id, month(order_date), year(order_date)sum(sales_amount)
# from Sales_tbl
# group by Order_id, Customer_id, month(order_date), year(order_date)order by month asc, year



# 	Jan 	Feb
# 2022
# 2023
# 2024



# # Given a DataFrame with OrderID, OrderDate, Sales, 
# # how would you calculate the cumulative sales per customer?


# # df  = pd.dataframe(data)

# df['CumulativeSales'] = df.groupby('CustomerID')['Sales'].cumsum()

# # write a query to find only those customers who have the same salary



# # Select customer.customer_id,customer.Salary Salary.customer_salary
# # from Customer as 'customer'
# # join Customer as 'Salary' 
# # on customer.Salary = Salary.Salary
# # and customer.Customer_Id <> salary.customer_id




















 