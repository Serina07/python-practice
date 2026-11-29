# strings = ['Hello', 'World', 'Python']

# print(" ".join(strings))
# print(",".join(strings))
# print("\n".join(strings))
# print("-".join(strings))
# print("".join(strings))

L = [1,2,2,3]
L2 = [4,5]

L.append(4)
print('appended list: ', L) 

last_item = L.pop()
print('popped list: ', last_item)

index = L.index(2)
print('index of L(2): ',index)

count = L.count(2)
print('L count: ',count)

L.extend(L2)
print('extended list: ',L)

combined_list = L + L2
print('combined list: ', combined_list)

L.insert(1,2)
print('inserted list: ',L)

L.remove(2)
print('removed list: ',L)

L.pop(2)
print('popped list: ', L)
