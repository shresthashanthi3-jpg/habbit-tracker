water_info = ("Water Intake", "Liters", 7, True)
print(water_info)

weekly_water = (2, 1, 3, 2, 1, 2, 3)
print(weekly_water)

print("Total days tracked:", len(weekly_water))

print("Day 1:", weekly_water[0], "liters")
print("Day 4:", weekly_water[3], "liters")

first_three_days = weekly_water[0:3]
print("First three days:", first_three_days)

weekend_days = weekly_water[5:7]
print("Weekend days:", weekend_days)

weekly_water = weekly_water + (2,)
print("After adding one more day:", weekly_water)

good_days = weekly_water.count(2) + weekly_water.count(3)
low_days = weekly_water.count(1)

print("Good hydration days:", good_days)
print("Low hydration days:", low_days)

good = 0
low = 0

for i in range(len(weekly_water)):
    if weekly_water[i] >= 2:
        good += 1
    else:
        low += 1

if good > low:
    print("Great hydration this week!")
else:
    print("Drink more water next week!")

print("")
print("===== WEEKLY WATER TRACKER =====")
print("Tracker Name:", water_info[0])
print("Weekly Record:", weekly_water)
print("Good Days:", good)
print("Low Days:", low)
print("================================")