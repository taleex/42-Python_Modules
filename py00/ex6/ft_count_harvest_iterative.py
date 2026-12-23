def ft_count_harvest_iterative():
    days_harvest = int(input("Days until harvest: "))
    for i in range(1, days_harvest + 1):
        print(f"Day {i}")
    print("Harvest time!")
