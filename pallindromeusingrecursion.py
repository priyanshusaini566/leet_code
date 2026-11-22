count=0

def pallin(n):
    global count
    if n>0:
        rem=n%10
        count=count*10+rem
        n=n//10
        pallin(n)

    return count


print(pallin(121))