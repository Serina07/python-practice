# software bug tracking system

# 1 ask to enter the project name, bug ID and bug description
project_name = input("Enter the name of your project: ")
bug_ID = input("Enter the bug ID: ")
bug_description = input("Enter the description of the bug: ")

# 2 ask for the severity score of the bug
bug_severity_score = int(input("Enter the severity score of the bg(1-5): "))

# 3 ask for the estimated hours req to fix the bug
fixing_hrs = float(input("Enter the estimated hours required to fix the bug: "))

# 4 ask for the developer's hourly rate
hourly_rate =  float(input("Enter the developer's hourly rate($): "))

# 5 ask whether the bug is reproducible(yes or no)
reproducibe = input("Is the bug reproducible? yes/no): ").lower()

# 6 calculate the estimated fixing cost
fixing_cost = fixing_hrs * hourly_rate 

# 7 calculate the testing time as 25% of the fixing hours
testing_hrs = fixing_hrs * 0.25

# 8 calculate the total estimated development time and cost, including testing
total_hours = fixing_hrs + testing_hrs   #total development time
testing_cost = testing_hrs * hourly_rate
total_cost = testing_cost + fixing_cost  #total development cost

# use comparision operators to

is_critical = bug_severity_score >= 4  # for severity
req_more_than_8_hrs = fixing_hrs >8    #fixing the bug requires more than 8 hrs
cost_exceeds_1000 = total_cost >1000   # total estimated costs exceeds $1000
require_urgent_attention = is_critical and reproducibe == "yes"

# formatted bug report using f-string

print("-" * 50)
print("SOFTWARE BUG TRACKING REPORT\n")
print("-" * 50)

print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_ID}")
print(f"Bug Description: {bug_description}")
print(f"Severity Score: {bug_severity_score}")
print(f"Reproducible ?: {reproducibe.capitalize()}")

print("-" * 50)
print("TIME AND COST ESTIMATION")
print("-" * 50)

print(f"The estimated hours to fix the bug: {fixing_hrs:.2f} hours")
print(f"The testing time : {testing_hrs:.2f} hours")
print(f"The total estimated development time: {total_hours:.2f} hours")

print(f"The hourly rate for developer : ${hourly_rate:,.2f}")
print(f"The estimated fixing cost: ${fixing_cost:,.2f}")
print(f"The estimated testing cost: ${testing_cost:,.2f}")
print(f"The total estimated development cost: ${total_cost:,.2f}")

print("-" * 50)
print("BUG STATUS")
print("-" * 50)

print(f"Is the bug critical ?: {'Yes' if is_critical else 'No'}")
print(f"Requires more than 8 hours ?: {'Yes' if req_more_than_8_hrs else 'No'}")
print(f"Cost exceeds more than $1,000 ?: {'Yes' if cost_exceeds_1000 else 'No'}")
print(f"Does the bug require urgent attention ?: {'Yes' if require_urgent_attention else 'No'}")

print("-" * 50)
print("END OF REPORT")
print("-" * 50)
