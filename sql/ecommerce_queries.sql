use ai_ecommerce;

#BASIC QUERIES#

#1.Total Oders
Select Count(DISTINCT order_id) AS Total_Orders
From ecommerce_sales; 

#2.Total Customers
Select Count(distinct customer_id) as TotalCustomers
From ecommerce_sales; 

#3.Total Revenue
Select Round(Sum(Revenue)) as Total_Revenue 
From ecommerce_sales; 

#4.Average Order Value 
Select Round(Avg(Revenue),2) as Avg_Order_Value
From ecommerce_sales; 

#5.Average Review Score
Select Round(Avg(review_score),2) as Avg_Review 
From ecommerce_sales;

#Sales Analysis#

#6.Revenue by Year
Select Purchase_Year,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
Group by Purchase_Year; 

#7.Revenue by Month
Select Purchase_Month,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by Purchase_Month; 

#8.Revenue by Quarter
Select Purchase_Quarter,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
Group by Purchase_Quarter; 

#9.Orders by Weekday
Select Week_Day,Count(order_id) as Orders
From ecommerce_sales
group by Week_Day; 

#10.Average Delivery Days
Select Round(Avg(Delivery_Days),2) as Avg_Delivery
From ecommerce_sales; 

#11.Customers by State
Select customer_state,Count(Distinct customer_id) as Customers
From ecommerce_sales
Group by customer_state
order by Customers Desc; 

#12.Customers by City
Select customer_state,Count(Distinct customer_id) As Customers
From ecommerce_sales
Group by customer_state
order by Customers Desc; 

#13.Top 10 Customers by Revenue
Select customer_id,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by customer_id
Order by Revenue Desc
Limit 10; 

#14.Repeat Customers
Select customer_id,Count(order_id) as Orders
From ecommerce_sales
group by customer_id
having Count(order_id) >1;

#Product Analysis#

#15.Top Selling Categories
select product_category_name_english,
Count(order_id) as Orders
From ecommerce_sales
group by product_category_name_english
Order by Orders Desc; 

#16.Revenue by Category
Select product_category_name_english,round(sum(Revenue),2) as Revenue
From ecommerce_sales
group by product_category_name_english
order by Revenue Desc; 

#17.Average Price by Category 
Select product_category_name_english,
Round(Avg(price),2) as AvgPrice
From ecommerce_sales
group by product_category_name_english; 

#18.Highest Revneue Product
Select product_id,round(sum(Revenue),2) as Revenue
from ecommerce_sales
group by product_id 
order by Revenue Desc
Limit 10; 

#Seller Analysis

#19.Top Sellers
Select seller_id,count(order_id) as Orders
From ecommerce_sales
Group by seller_id
Order by Orders Desc 
Limit 10; 

#20.Revenue by Seller
Select seller_id,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by seller_id
Order by Revenue Desc
limit 10; 

#Payment Analysis#

#21.Payment Method Distribution
Select payment_type,Count(*) as Orders
From ecommerce_sales
group by payment_type; 

#22.Revenue by payment Method
Select payment_type,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by payment_type; 

#Review Analysis#

#23.Average Rating by Category

select product_category_name_english,Round(Avg(review_score),2) as Rating
From ecommerce_sales
Group by product_category_name_english; 

#24.Rating Distribution
select review_score,Count(*) as Reviews
From ecommerce_sales
group by review_score; 

#High Value Orders#

#25.Count High Value Orders
Select High_Value_Order,Count(*) as Orders
From ecommerce_sales
group by High_Value_Order;

#26.Revenue from High Value Orders
select High_Value_Order,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by High_Value_Order; 

#Delivery Analysis#

#27.Fastest Deliveries
select order_id,Delivery_Days 
from ecommerce_sales
order by Delivery_Days asc
limit 10;

#28.Slowest Deilveries
Select order_id,Delivery_Days
From ecommerce_sales
Order by Delivery_Days Desc
Limit 10; 

#State Analysis#

#29.Revenue by State
Select customer_state,Round(Sum(Revenue),2) as Revenue
From ecommerce_sales
group by customer_state
order by Revenue Desc; 

#30.Orders by State
Select customer_state,Count(order_id) as orders
From ecommerce_sales
group by customer_state
order by Orders Desc; 

#Advanced Queries#

#31.Top 5 Categories by Average Revenue
Select product_category_name_english,Round(Avg(Revenue),2) as Avg_Revenue
From ecommerce_sales
group by product_category_name_english
order by Avg_Revenue Desc
Limit 5; 

#32.Monthly Orders
select Purchase_Month,Count(Distinct order_id) as Orders
From ecommerce_sales
Group by Purchase_Month; 

#33.Ordes per Seller 
Select seller_id,Count(Distinct order_id) as Total_Orders
From ecommerce_sales
group by seller_id
order by Total_Orders Desc; 

#34.Categories with Review Score Above 4
Select product_category_name_english,Round(Avg(review_score),2) as Avg_Review
From ecommerce_sales
group by product_category_name_english
having Avg(review_score) > 4; 

#35.Top 10 Cities by Revenue
Select customer_city,Round(Sum(Revenue),2) as Revenue
from ecommerce_sales
group by customer_city
order by Revenue Desc
Limit 10;