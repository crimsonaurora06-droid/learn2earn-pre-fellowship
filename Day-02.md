# input, output and symbol 

## Transport fare calculator 

if Number_of_passenger<1:
  return "Passenger should be at least 1."
else:
  Total_fare = Fare_per_passenger * Number_of_passenger
  return Total_fare

## knowledge check 
- input is the number you enter and operation your want
- output is the expected outcome or final answer 
- -2 is not a normal case because in reallife you can't have a negative passenger, and if we use it it will give us a negative answer which doesn't make sense in a Transport fare calculator. 


# cases     | Fare_per_passenger | Number_of_passenger | Expected Output
Normal case | 1000               | 3                   | 3000
Zero case   | 1000               | 0                   | passenger should be at least 1 
Negative case| 1000              | -2                  | passenger should be at least 1 
