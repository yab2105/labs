a=0
b=21
x=[]
while b>a:
    x.append(a)
    a+=1
def summary_odd(numbers):
    summary=0
    for i in numbers:
        if i%2 !=0:
            summary+=i
    return summary
def summary_even(numbers):
    summary=0
    for i in numbers:
        if i%2 ==0:
            summary+=i
    return summary
summary_odd_=summary_odd(x)
summary_even_=summary_even(x)
print(f'{round(summary_odd_)} {round(summary_even_)}')