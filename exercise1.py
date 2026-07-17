#start
valid = 0
low_rate = 0
mid_rate = 0
high_rate = 0
while True:
    rating = int(input('Enter rating : '))
    if rating == -1:
        break
    if rating < 1 or rating > 5:
        continue
    if  1 <= rating <= 2:
        low_rate = low_rate + 1
    if rating == 3:
        mid_rate = mid_rate + 1
    if 4 <= rating <= 5:
        high_rate = high_rate + 1
    valid = valid + 1
print('valid rating: ', valid)
print('low (1-2)',low_rate)
print('mid (3)',mid_rate)
print('high (4-5)',high_rate)
#stop
