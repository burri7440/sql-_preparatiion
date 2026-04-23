Before proceeding further let us understand the syntax of Analytic Functions. The syntax may vary for each function but below is the basic syntax.

Analytic_Function([ arguments ]) OVER ([partition_clause ] [ order_by_clause [ windowing_clause ] ])

An argument is the column on which the aggregation is done.

Partition Clause defines the group of rows upon which the aggregation needs to be done. For example in the previous example Partition is specified on Department_Id.

If Partition Clause is not specified the aggregation is done on all the records of the table.

SELECT 
  Employee_Id, 
  First_Name, 
  Department_Id, 
  Salary, AVG(Salary) OVER() AS AVG_SAL 
FROM EMPLOYEES;

Here the AVG_SAL is calculated for all the employees instead of department wise as partition clause is empty.

Order By Clause is used to order the rows with in the partition. If an analytic function behaves differently according to order of rows in a partition, the order by clause needs to be specified. We shall see more about this in below examples.

Windowing Clause just like partition clause gives a further degree of control over the window within which an analytic function can apply.

This is an extension of order by clause. So we can’t use windowing clause without order by clause.