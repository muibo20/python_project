print("welcome to the tip calculator ")
bill=float(input("what was the total "))
tip=int(input("what percentage tip would you like to give? 10 12 15"))
people=int(input("how many people too  split the bill ?"))
tip_as_percent=tip/100
tip_as_number=tip_as_percent*bill
total_bill=tip_as_number+bill
final_bill=total_bill/people
print(f"each person should pay{final_bill}")
