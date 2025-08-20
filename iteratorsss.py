# our_list = [23,445,665,465]
# our_iter = iter(our_list)
# #print(our_iter)

# print(next(our_iter))
# print(next(our_iter))


# class power_of_two:
#     def __init__(self,max = 0):
#         self.max = max
    
#     def __iter__(self):
#         self.n = 0
#         return self
    
#     def __next__(self):
#         if self.n <= self.max:
#             result = 2 ** self.n
#             self.n += 1
#             return result
#         else:
#             raise StopIteration
        
# print(power_of_two.__doc__)
# a = power_of_two(2)
# i = iter(a)
# print(next(i))
# print(next(i))
# print(next(i))

lst = [1,2,3,4,5]
for i in lst:
    print(i)

for i in range(7,18):
    print(i)

for i in range(7,18,3):
    print(i)