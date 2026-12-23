def ft_count_harvest_recursive():
    days_harvest = int(input("Days until harvest: "))
    current = 1

    def days(current, days_harvest):
        print(f"Day {current}")
        if current < days_harvest:
            days(current + 1, days_harvest)
    days(current, days_harvest)
    print("Harvest time!")
