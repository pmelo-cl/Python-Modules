def ft_count_harvest_iterative():
    days_to_harvest = range(int(input("Days until harvest: ")))
    for num in days_to_harvest:
        print(f"Day {num+1}")
    print("Harvest time!")
