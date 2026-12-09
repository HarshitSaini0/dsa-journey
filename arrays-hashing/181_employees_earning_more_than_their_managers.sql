/*
Problem: 181. employees-earning-more-than-their-managers
Link: https://leetcode.com/problems/employees-earning-more-than-their-managers/
Pattern: arrays-hashing
Difficulty: Easy
Date: 2026-12-09

--- PROBLEM DESCRIPTION ---
Find all employees who earn more than their managers from an Employee table containing id, name, salary, and managerId.

--- THOUGHT PROCESS ---
1. The Trap (Initial brute-force / wrong intuition / edge case missed):
   The user's first attempt used invalid SQL syntax (missing the ON clause in the JOIN and using == instead of =).

2. The Trigger (What constraint or keyword pointed to the optimal approach?):
   The requirement to compare an attribute of a row with another row in the same table triggers a self-join pattern.

3. Complexity:
   - Time: O(N^2) -> A self-join compares rows, effectively resulting in quadratic complexity in the worst case depending on the join implementation.
   - Space: O(N) -> The database engine stores the intermediate result set of the join operation in memory or on disk.

4. What Else? (Alternative approaches or trade-offs):
   You can also use a correlated subquery or a CROSS JOIN with a WHERE clause, though the INNER JOIN is generally the most readable and performant approach.
*/

select e1.name as Employee from employee e1 join on employee e2 where e1.managerID is not null and e1.salary > (select salary from employee where id == e1.managerid);


SELECT e1.name AS Employee
FROM employee e1
JOIN employee e2 ON e1.managerID = e2.id
WHERE e1.salary > e2.salary;


SELECT e1.name AS Employee
FROM employee e1
WHERE e1.managerID IS NOT NULL
  AND e1.salary > (SELECT salary FROM employee WHERE id = e1.managerID);
