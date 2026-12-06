def group_reverse(n):
    arr= [1,2,3,4,5,6]
    for i in range(0,6,n):
        arr[i:i+n] = arr[i:i+n][::-1]
    return arr
input("press enter")
print("group_reverse(2)=",group_reverse(2))
n = int(input("Group ize"))
guess = input("What is group_reverse(" + str(n) + ")?")
input("each chunk of n elements is flipped in place.press enter")
print("group_reverse(" + str(n) + ")=",group_reverse(n)," your guess:",guess)