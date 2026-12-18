def two_egg_drops(floors):
    drops = 0
    covered = 0
    while covered < floors:
        drops += 1
        covered += drops
    return drops


floors = 100
print(two_egg_drops(floors))
