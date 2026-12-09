
        if n<0:
            x=1/x
            n=-n

        p=1
        while n>0:
            if n%2==1:
                p=p*x
            
            x=x*x
            n=n//2

        return p