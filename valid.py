import re
#method returns Truee if the line should be skipped (blank or comment)
def isBlankOrComment(line):
    return line == "" or line.startswith("#")

#method returns True if all numeric fields are non-negative integers
def isNumeric(deadline, profit, duration, penalty, cost):
    fields = [deadline, profit, duration, penalty, cost]
    for f in fields:
        if not f.isdigit():      
            return False
    return True

#method returns True if the job_id has already been seen
def isDuplicate(job_id, seen_ids):
    return job_id in seen_ids   

# method returns True if duration > deadline 

def isDurationExceedsDeadline(deadline, duration):
    return int(duration) > int(deadline)

#method returns True if category only contains letters, digits, _ or - 
#instructor didn't specify whats the validation would be , so i made assumption
def isValidCategory(category):
    pattern = re.compile(r"^[A-Za-z0-9_\-]+$")
    return bool(pattern.match(category))
def isDependency()


MaximumBudget = 120
seen_ids = set() 
mainJobs = []
totalCost = 0

with open("jobs.txt", "r") as file:
    for NumOfLines, row in enumerate(file, start=1):   
        line = row.strip()

        if isBlankOrComment(line):
            continue

        parts = line.split()  

        if len(parts) != 8:
            print(f"Line {NumOfLines}: Expected 8 fields, found {len(parts)}")
            continue

        job_id, deadline, profit, duration, penalty, depends_on, category, cost = parts

        if not isNumeric(deadline, profit, duration, penalty, cost):
            print(f"Line {NumOfLines}: Numeric fields must be non-negative integers")
            continue

        if isDuplicate(job_id, seen_ids):              
            print(f"Line {NumOfLines}: Duplicate job ID '{job_id}' found")
            continue
        seen_ids.add(job_id)                           
        if isDurationExceedsDeadline(deadline, duration):
            print(f"Line {NumOfLines}: Duration {duration} exceeds deadline {deadline}")
            continue

        if not isValidCategory(category):             
            print(f"Line {NumOfLines}: Invalid category '{category}'")
            continue

        cost_int = int(cost)                       
        if totalCost + cost_int > MaximumBudget:      
            print(f"Line {NumOfLines}: Adding job '{job_id}' would exceed budget")
            continue
        totalCost += cost_int

        mainJobs.append(parts)