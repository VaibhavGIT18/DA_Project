CREATE DATABASE telecom_churn;
use telecom_churn;
    
-- count total customers
    
select count(*) as total_customers 
from teleco_churn;
    
-- find churn rate
select 
	count(*) as total_customers,
    sum(churn = 'Yes') as churned_customers,
    round(
		sum(churn = 'Yes') * 100.0 / count(*),
        2
	) as churn_rate
from teleco_churn;

-- calculate average monthly charges
select round(avg(monthlycharges),2)
as average_monthly_charges
from teleco_churn;

-- find customers with the highest monthly bills
select customerID, monthlycharges
from teleco_churn
order by monthlycharges desc
limit 10;

-- analyze churn by contract type
select 
	contract, 
    count(*) as total_customers,
    sum(churn = 'Yes') as churned_customers,
    round(
		sum(churn = 'yes')* 100.0/ count(*),
        2
	) as churn_rate
    from teleco_churn
    group by contract;


-- find internet service-wise customer count 

select 
	internetservice,
    count(*) as total_customers 
from teleco_churn
group by internetservice;


-- analyze payment mehthod distribution 
select 
	paymentmethod,
    count(*) as total_customers
from teleco_churn
group by paymentmethod
order by total_customers desc;

-- rank customers based on monthly charges 

select 
	customerid,
    monthlycharges,
    rank() over(
		order by monthlycharges desc
	) as customer_rank
from teleco_churn;

-- find tenure-wise churn

select 
	case
		when tenure<=12 then 'new'
        when tenure<=48 then 'Medium-term'
        else 'Long-term'
	end as tenure_group,
    count(*) as total_customers,
    sum(churn = 'yes')as churned_customer,
    round(
		sum(churn = 'Yes') * 100.0/ count(*),
        2
	) as churn_rate
from teleco_churn
group by tenure_group;


-- calculate average tenure by contract type

select 
	contract,
    round(avg(tenure),2)as average_tenure
    from teleco_churn
group by contract;
