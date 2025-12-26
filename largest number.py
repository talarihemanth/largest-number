
def largest_number(arr):
    maxim=arr[0]
    for i in range (len(arr)):
        if arr[i]>maxim:
            maxim=arr[i]
    return maxim
arr=list(map(int,input().split()))
print(largest_number(arr))



 
