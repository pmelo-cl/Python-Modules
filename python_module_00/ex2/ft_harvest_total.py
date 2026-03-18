def ft_harvest_total():
    day = 1
    harvest = 0
    while day < 4:
        harvest += int(input(f"Day {day} harvest: "))
        day += 1
    print(f"Total Harvest: {harvest}")
