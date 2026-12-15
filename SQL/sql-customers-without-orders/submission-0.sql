-- Write your query below

with cte as (select * from customers cust full outer join orders o on cust."id"=o."customer_id")
select "name" from cte where "customer_id" is null