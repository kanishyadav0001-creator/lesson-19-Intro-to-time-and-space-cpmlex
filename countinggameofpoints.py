#PART 1: The promblem - set n=4 rounds--------------------------
#In a game: rpund 1 = 1 point,round 2 = 2 points, round 3 = 3 points, round 4 = 4 points

#we will solve "Find the total "Three ay ad countthe points for n rounds" in two ways: 1) by using a formula, and 2) by using a loop


from time import time


from time import time


n = 4
print("== Counting Game of Points (n =", n, "rounds)==")
print()

#PART-2 : Formula way - always 1 step----------------------------
#algorithm : use the shortcut formula to get the answer instantly
#pseudocode:total= n * (n + 1) // 2
#time cost : 1 step -stays the same no matter how big n is
#space cost : 1 variable (total)

total = n* (n+ 1) // 2
print("FORMULA WAY:", total, "| step =1 ")


#PART-3 : Formula way - always 1 step----------------------------
#algorithm : use the shortcut formula to get the answer instantly
#pseudocode:total= n * (n + 1) // 2
#time cost : 2 step -stays the same no matter how big n is
#space cost :2 variable (total)


total = 0 
steps = 0 
for round_num in range(1, n + 1):
    total += round_num
    steps += 1
print("LOOP WAY:", total, "| steps =", steps)


#PART-4 : Formula way - always 1 step----------------------------
#algorithm : use the shortcut formula to get the answer instantly
#pseudocode:total= n * (n + 1) // 2
#time cost : reoughtly n*n steps - explored as n grows!
# space cost : 3 variable (total)

total = 0 
steps = 0 
for round_num in range(1, n + 1):
    total += 1
    steps += 1
print("NESTED LOOP WAY:", total, "| steps =", steps)

#part 5: try  n = 10 and see what happens to the steps-----------
n = 10
nested_steps = 0
for round_num in range(1, n + 1):
    for point in range(1, round_num + 1):
        nested_steps += 1

print()
print("======now with n =", n, "rounds======") 
print("Formula way :steps = 1      (always just 1 step)")
print("Loop way : steps =", n, " (grows linearly with n)")
print("Nested loop way : steps =", nested_steps, " (grows quadratically with n)")
print()
print("Same answer -- but very differe costs.That is time")      
