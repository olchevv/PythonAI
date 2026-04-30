import threading


# #1
# def find_max(numbers):
#     maximum = max(numbers)
#     print(f"Maximum is: {maximum}")
#
# def find_min(numbers):
#     minimum = min(numbers)
#     print(f"Minimum is: {minimum}")
#
# nums = [int(x) for x in input("Введіть числа через пробіл").split()]
#
# t1 = threading.Thread(target=find_max, args=(nums,))
# t2 = threading.Thread(target=find_min, args=(nums,))
# t1.start()
# t2.start()
# t1.join()
# t2.join()
