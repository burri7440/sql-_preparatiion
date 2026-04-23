SELECT 
  Employee_Id, 
  First_Name, 
  Department_Id, 
  Salary, 
  SUM(Salary) OVER(PARTITION BY Department_Id ORDER BY Employee_Id) AS CUML_SAL 
FROM EMPLOYEES ORDER BY Employee_Id;

The order by clause addition changed the behavior of the sum function allowing it to calculate the cumulative sum.

For emp_id 100, the CUML_SAL is calculated as SUM(24000) =24000
For emp_id 101, the CUML_SAL is calculated as SUM (24000,17000) =41000
For emp_id 102, the CUML_SAL is calculated as SUM (24000,17000,17000) =58000