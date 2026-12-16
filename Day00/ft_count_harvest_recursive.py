def ft_help(i,day):
    if i > day:
        return
    print(f"Day {i}")
    i += 1
    ft_help(i, day)

def ft_count_harvest_recursive():
    i = 1
    day = int(input("Days until harvest: "))
    ft_help(i, day)
    print("Harvest time!")