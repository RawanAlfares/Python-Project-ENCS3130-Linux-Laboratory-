import re

NumOfLines=0
MaximumBudget = 120 
jobIDs=[]
mainJobs=[]
Costs=0
with open("jobs.txt","r") as file:
    for row in file:
            line=row.strip()
            if isBlankOrComment(line):
                    continue
            if not isEight(line):
                print(f"Line {NumOfLines}: Expected 8 fields, found {len(parts)}")
                continue    
            parts=line.split()
            job_id, deadline, profit, duration,penalty, depends_on, category, cost = parts
            isNumeric(deadline, profit, duration, penalty, cost)
            if not isNumeric(deadline, profit, duration, penalty, cost):
                print(f"Line {NumOfLines}: Numeric fields must be non-negative integers")
                continue
            jobIDs.append(job_id)
            if isDuplicate(job_id, jobIDs):
                print(f"Line {NumOfLines}: Duplicate job ID '{job_id}' found")
                continue
            if isDurationExceedsDeadline(deadline, duration):
                print(f"Line {NumOfLines}: Duration {duration} exceeds deadline {deadline}")
                continue
            Costs+=cost
            if Costs>MaximumBudget:
                print("Total cost exceeds maximum budget")
                break

#method check if the line is blank or comment
def isBlankOrComment(line):
        return line=="" or line.startswith("#")

#method check if the line has 8 fields
def isEight(line):
        parts=line.split()
        if len(parts)!=8:
            return False
    return True

#method check if the numeric fields are non-negative integers    
def isNumeric(deadline, profit, duration, penalty, cost):
        if deadline.isdigit() and profit.isdigit() and duration.isdigit() and penalty.isdigit() and cost.isdigit():
            if int(deadline) >= 0 and int(profit) >= 0 and int(duration) >= 0 and int(penalty) >= 0 and int(cost) >= 0:
                return True
    return False

#method reject duplicate job ID's
def isDuplicate(job_id, job_ids):
    if len(jobIDs)==len(set(jobIDs)):
        return False
    return True

#method check if the duration exceeds their deadline
def isDurationExceedsDeadline(deadline, duration):
    if duration>deadline:
        return True
    return False

# method check if the category is valid 
# course instructor didnt specify the valid categories,
# so I assumed that the category can only contain letters, numbers, underscores, and hyphens.
def isValidCategory(category):
    _VALID_CATEGORY = re.compile(r"^[A-Za-z0-9_\-]+$")
    if _VALID_CATEGORY.match(category):
        return True
    return False