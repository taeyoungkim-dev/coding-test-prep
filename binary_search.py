data_list = [7, 14, 22, 35, 48, 51, 69, 72, 85, 99, 103, 115]

target_1 = 72
target_2 = 50

#What sort algoritm did it use
#argsort
sorted_data_index_list = sorted(range(len(data_list)),key=lamda i : arr[i])

head = 0
tail = len(data_list)-1
mid = 0

while head<=tail:
    
    mid = (head+tail)//2
    if mid = target_1:
        print("Target_1 is founded in ")