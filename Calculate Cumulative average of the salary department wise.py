SELECT 
  Employee_Id, 
  First_Name, 
  Department_Id, 
  Salary, 
  AVG(Salary) OVER(PARTITION BY Department_Id ORDER BY Employee_Id) AS AVG_SAL 
FROM EMPLOYEES ORDER BY Employee_Id;