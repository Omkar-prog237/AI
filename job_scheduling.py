# Job Scheduling Problem (User Input)

n = int(input("Enter number of jobs: "))
jobs = []

for i in range(n):
    job_id = input(f"Enter Job ID for job {i+1}: ")
    deadline = int(input(f"Enter deadline for {job_id}: "))
    profit = int(input(f"Enter profit for {job_id}: "))
    jobs.append({'id': job_id, 'deadline': deadline, 'profit': profit})

# Sort jobs by profit descending
jobs.sort(key=lambda x: x['profit'], reverse=True)
max_deadline = max(job['deadline'] for job in jobs)
slots = [None] * max_deadline
total_profit = 0

for job in jobs:
    for d in range(job['deadline'] - 1, -1, -1):
        if slots[d] is None:
            slots[d] = job['id']
            total_profit += job['profit']
            break

print("\nJobs scheduled:", [j for j in slots if j])
print("Total profit:", total_profit)
