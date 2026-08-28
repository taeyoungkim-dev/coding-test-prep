data_list = [7, 14, 22, 35, 48, 51, 69, 72, 85, 99, 103, 115]

target_1 = 72
target_2 = 50

data_list = sort(data_list)

head = 0
tail = len(data_list)
mid = (tail+1)//2

while True:
    if head==mid or mid==tail:
        print("target_1 is not in data_list")
        break
    if data_list[mid] == target_1:
        print(f"target_1's index is {mid}")
        break
    if data_list[mid] > target_1:
        