# TUPLE-1
my_tuple = ("a", "b", "c", "d")

result = tuple((i, my_tuple[i]) for i in range(len(my_tuple)))

print(result)
