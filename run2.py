# run2.py
# Myreen Hawlader
#
# protoype of a run calculator 
#
print("Run calculator")
distance = float(input("Enter distance in km:"))

# initialize the variables 
num_runs = 0
total_time = 0

# create an indefinite while loop 
while True:
    # ask user for time 
    run_time = input(f"Enter time in minutes for a {distance:.0f} km run:")
    # will exit if input is just the enter key
    if run_time == "":
        break
    # totaling the run time and incrementing the number of runs 
    else:
        run_time = float(run_time)
        num_runs += 1
        total_time += run_time
        
# creating average if number of runs is > 0 
if num_runs > 0:
    ave = total_time / num_runs
    ave_pace = ave / distance # divide average time by distance to get average pace 
    print(f"Your average {distance:.0f} km time is {ave:.1f} minutes.")
    print(f"Your average pace is, {ave_pace:.1f} min/km.")
