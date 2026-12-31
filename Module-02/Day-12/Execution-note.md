# Day 12 – Execution Note

## What I learned
I learned how to build a simple transport-fare calculator using Python. I also learned how to use `if` and `else` statements.

## How my program works
The program uses variables to store the fare per passenger and the number of passengers. It multiplies both values to calculate the total fare.

## What I learned about conditions
I learned that `if` checks whether a condition is true. If the condition is false, then Python executes the `else` statement.

## Testing
I tested my calculator with:
- 7 passengers: It displayed the total fare.
- 0 passengers: It displayed a message saying the passenger count must be positive.
- -3 passengers: It displayed the same message for 0. 

## Mistake and correction
I mistakenly changed the comparison value in my `if` statement to -6 instead of changing the passenger variable when testing. I corrected it by changing the condition back to `number_of_passenger > 0`.

## Important lesson
I learned how to use `if` and `else` statements. I also learned that having an expected output helps me identify when my source code is not working as expected.