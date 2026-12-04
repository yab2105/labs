def is_even(number):
    if number%2==0:
        return True
    elif number%2!=0:
        return False
while True:
    try:
        number = int(input('Введіть число '))
        break
    except ValueError:
        print('Введіть ціле число')
if is_even(number):
    print('Число парне')
elif not is_even(number):
    print('Число непарне')