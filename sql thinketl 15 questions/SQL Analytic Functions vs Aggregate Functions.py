SQL Analytic Functions vs Aggregate Functions
Aggregate Functions
Compute a single result for a group of rows.
Common examples: SUM(), COUNT(), AVG(), MIN(), MAX().
Used with GROUP BY (or across the entire result set).
Output is one row per group.

Example:
SELECT dept, SUM(salary) FROM employees GROUP BY dept;

After aggregation, row-level detail is lost unless joined back.

Analytic Functions
Compute values over a window of rows while preserving all rows.
Also called window functions.
Common examples: ROW_NUMBER(), RANK(), SUM() OVER(...), AVG() OVER(...).
Use OVER() with optional PARTITION BY and ORDER BY.
Output returns a result for every input row.

Example:
SELECT emp, dept, salary, SUM(salary) OVER(PARTITION BY dept) AS dept_total FROM employees;

Key Differences
Aggregate functions collapse rows into groups; analytic functions do not.
Analytic functions can access both row-level detail and group-level aggregates simultaneously.
Aggregate functions are often used for summary reports; analytic functions are used for running totals, rankings, and comparisons within partitions.
When to Use Which
Use aggregate functions when you need summary metrics by group.
Use analytic functions when you need per-row results plus context from other rows (e.g. cumulative sums, row ranks, moving averages)