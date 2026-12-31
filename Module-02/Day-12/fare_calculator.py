fare_per_passenger = 500
number_of_passenger = 7

#using the if statement to make the calculator calculate the fare when the passenger count is valid

if number_of_passenger > 0:
   total_fare = fare_per_passenger * number_of_passenger
   print(f"Total fare: ${total_fare}")
else:
   print("Passengers count must be positive.")