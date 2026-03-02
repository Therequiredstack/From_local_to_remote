name = "Rahul"
goal = "development"

Name = "name"
Goal = "goal"
profile = {
    Name: name,
    Goal: goal,
   
}

skills = [1,2,"magic",profile]

for s in skills:
    if isinstance(s, dict):
        for task, tool in s.items():
            print(f"{task},{tool}")

print(skills[3])




def plan_day(hour):
    if hour <= 7:
        return "sleep"
    elif hour >= 9 and hour <= 17:
        return "work"   
    else:
        return "relax"    

hour = [34,12,5,10]     

for h in hour:
   hourr = plan_day(h)
   print(f"for {h},do {hourr}")
