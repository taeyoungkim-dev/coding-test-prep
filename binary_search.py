data_list = [7, 14, 22, 35, 48, 51, 69, 72, 85, 99, 103, 115]

target_1 = 72
target_2 = 50

#Why not quick sort?
#Because normally data is sorted partially
#timsort = merge sort + insert sort
#argsort
argsorted_list = [range(len(data_list)),key = lamda i : data_list[i]]

head = 0
tail = len(data_list)-1
mid = 0

while head<=tail:
    mid = (head+tail)//2
    if data_list[argsorted_list[mid]] == target_1:
        print(f"Target_1's index is {mid}")
        break
    elif data_list[argsorted_list[mid]]<target_1:
        
        