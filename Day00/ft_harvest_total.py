def ft_harvest_total():
    i = 1
    result = 0
    while i <= 3:
        result += int(input(f"Day {i} harvest: "))
        i += 1
    print(f"Total harvest: {result}")