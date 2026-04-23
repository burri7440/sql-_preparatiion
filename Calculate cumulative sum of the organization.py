SELECT 
  Employee_Id, 
  First_Name, 
  Department_Id, 
  Salary, 
  SUM(Salary) OVER(ORDER BY Employee_Id) AS CUML_SAL 
FROM EMPLOYEES ORDER BY Employee_Id;


