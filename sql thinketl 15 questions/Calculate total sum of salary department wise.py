SELECT 
  Employee_Id, 
  First_Name, 
  Department_Id, 
  Salary, 
  SUM(Salary) OVER(PARTITION BY Department_Id) AS SUM_SAL 
FROM EMPLOYEES ORDER BY Employee_Id;

Here sum of salary per department is calculated and displayed against each employee record.

For Department_ID=90, the sum is calculated as SUM(24000,17000,17000)=58000
