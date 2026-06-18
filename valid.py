import re

class Job:
    def __init__ (self,job_id,deadline,profit,duration,penalty,depends_on,category,cost):
        self.job_id=job_id
        self.deadline=int(deadline)
        self.profit=int(profit)
        self.duration=int(duration)
        self.penalty=int(penalty)
        self.depends_on= None if depends_on =="-" else depends_on
        self.category=category
        self.cost=int(cost)
        self.net_value=self.profit+self.penalty

    def __str__(self):
        dep = self.depends_on if self.depends_on else "-"
        return (f"Job({self.job_id} | deadline={self.deadline} | profit={self.profit} | "
                f"duration={self.duration} | penalty={self.penalty} | "
                f"depends_on={dep} | category={self.category} | cost={self.cost})")

_VALID_CATEGORY = re.compile(r"^[A-Za-z0-9_\-]+$")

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
    return bool(_VALID_CATEGORY.match(category))

#method that detect the circuilar dependency
def DetectCircularDependency(jobs):
    dependency={}
    for job in jobs:
        dependency[job.job_id]=job.depends_on

    for job in jobs:
        current=job.job_id
        visited=[]
        while current is not None:
            if current in visited:
                cycle="->".join(visited+[current])
                raise ValueError(f"Circular dependency detected: {cycle}")
            visited.append(current)
            if current not in dependency:
                break
            current=dependency[current]

seen_ids = set() 
mainJobs = []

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

        if isDurationExceedsDeadline(deadline, duration):
            print(f"Line {NumOfLines}: Duration {duration} exceeds deadline {deadline}")
            continue

        if not isValidCategory(category):             
            print(f"Line {NumOfLines}: Invalid category '{category}'")
            continue

        if mainJobs:
            mainJobs.sort(key=lambda job: (-job.net_value, job.deadline, job.duration, job.cost))
        job = Job(job_id, deadline, profit, duration, penalty, depends_on, category, cost)
        seen_ids.add(job_id)                           
        mainJobs.append(job)

# if the file is empty
if not mainJobs:
    print("No valid jobs were loaded.")
else: # check if the job dependency is valid (Missing dependency target)
    all_ids={job.job_id for job in mainJobs}
    invalid_deps=[]
    for job in mainJobs:
        if job.depends_on and job.depends_on not in all_ids:
            print(f"Job '{job.job_id}' depends on unknown job '{job.depends_on}'")
            invalid_deps.append(job)
    for job in invalid_deps:
        mainJobs.remove(job)
    try:
        DetectCircularDependency(mainJobs)
    except ValueError as error:
        print(f"Error: {error}")
        mainJobs = []