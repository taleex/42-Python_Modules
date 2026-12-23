def ft_harvest_total():
    i = 1
    total = 0
    while i < 4:
        total += int(input(f"Day {i} harvest: "))
        i += 1
    print(f"Total harvest: {total}")

    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    print(f"Total harvest: {day1 + day2 + day3}")
