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
