def is_even(number):
    if number%2==0:
        return True
    elif number%2!=0:
        return False

def main():
    while True:
        raw = input('Введіть число: ').strip()
        digits = raw[1:] if raw.startswith(('+', '-')) else raw
        if digits.isascii() and digits.isdigit():
            number = int(raw)
            break
        else:
            print('Введіть ціле число')
    if is_even(number):
        print('Число парне')
    elif not is_even(number):
        print('Число непарне')

if __name__ == "__main__":
    main()