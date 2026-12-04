total_minute = 0
READ (Day_01, Day_02, Day_03)
  if Day_01 >= 0
    Add it to total_minute
  ElSE
    Skip it
  if Day_02 >= 0 
    Add it to the total_minute
  ElSE
    skip it
  if Day_03 >= 0 
    Add it to the total_minute
  ElSE
    skip it


  ##Example
               Day_01|  Day_02|  Day_03| output 
Normal example    20 |      30|    40  |   90
Empty example      0 |       0|     0  |   0
Invalid example    25|      -5|     35 |   60



##Knowledge check
* The empty results value will be 0 cause the total_minute start at 0
* if a value is in text rather than a value I will document add a numerical value.



Short Explanation of My Design:
The reason I set Total_minute = 0 at the start is to have a clean starting point to add the numbers onto, and so that in an empty case where there is nothing to add, the output safely stays 0. I also used the >= 0 rule so that whatever value is entered for Day 1, Day 2, and Day 3, as long as it is 0 or higher, it counts as a valid number and gets added up—while any negative number like -1, -2, or -3 is rejected immediately.
