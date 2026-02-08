import random
import time

my_list = [5, 6, 1, 13, 237, 9, -9]

def random_list(length):
    l = [random.randint(-50, 9999) for i in range(length)]
    return l

def bubble_sort(target_list):
    for sorted_count in range(len(target_list)):
        swapped = False
        for i in range(len(target_list) - sorted_count - 1):
            if target_list[i] > target_list(i + 1):
                target_list[i], target_list[i + 1] = target_list[i + 1], target_list[i]
                swapped = True
        if not swapped:
            break
    return target_list


start_a = time.time()
random_list(10000)
print(time.time() - start_a)
