def is_even(number):
    full_number=round(int(number),2)
    if full_number%2==0:
        return True
    elif full_number%2!=0:
        return False
number = input('Введіть число ')
if is_even(number):
    print('Число парне')
elif not is_even(number):
    print('Число непарне')