start_of_list=0
end_of_list=21
list_of_x=[]
while end_of_list>start_of_list:
    list_of_x.append(start_of_list)
    start_of_list+=1
def to_sum_odd(numbers):
    sum_odd=0
    for number in numbers:
        if number%2 !=0:
            sum_odd+=number
    return sum_odd
def to_sum_even(numbers):
    sum_even=0
    for number in numbers:
        if number%2==0:
            sum_even+=number
    return sum_even
sum_odd_=to_sum_odd(list_of_x)
sum_even_=to_sum_even(list_of_x)
print(f'Сума парних: {round(sum_odd_)} \nСума непарних : {round(sum_odd_)}')