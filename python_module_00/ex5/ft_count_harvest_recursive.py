def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def rec(current):
        if current <= days:
            if (current != 0):
                print(f"Day {current}")
            if current == days:
                print("Harvest time!")
            else:
                rec(current + 1)
    rec(0)

if __name__ == "__main__":
    ft_count_harvest_recursive()