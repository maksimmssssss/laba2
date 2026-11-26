UA = 'АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ'
EN = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def vigenere(text, key, alphabet, decrypt=False):
    text = text.upper()
    key = key.upper()
    if not key or any(c not in alphabet for c in key):
        raise ValueError('Ключ повинен містити лише літери обраного алфавіту')
    result = ''
    j = 0
    for c in text:
        if c in alphabet:
            k = alphabet.index(key[j % len(key)])
            if decrypt:
                k = -k
            result += alphabet[(alphabet.index(c) + k) % len(alphabet)]
            j += 1
        else:
            result += c
    return result


def trithemius(text, a, b, alphabet, decrypt=False):
    result = ''
    p = 0
    for c in text.upper():
        if c in alphabet:
            k = a * p + b
            if decrypt:
                k = -k
            result += alphabet[(alphabet.index(c) + k) % len(alphabet)]
            p += 1
        else:
            result += c
    return result


def find_key(cipher, known, length, alphabet):
    cipher = ''.join(c for c in cipher.upper() if c in alphabet)
    known = ''.join(c for c in known.upper() if c in alphabet)
    if length <= 0 or min(len(cipher), len(known)) < length:
        raise ValueError('Недостатньо відомих літер або неправильна довжина ключа')
    key = ''
    for i in range(length):
        k = (alphabet.index(cipher[i]) - alphabet.index(known[i])) % len(alphabet)
        key += alphabet[k]
    if vigenere(cipher[:len(known)], key, alphabet, True) != known:
        raise ValueError('Відомий текст не відповідає ключу або шифротексту')
    return key


def examples():
    print('1:', vigenere('ЗАХИСТ ДАНИХ', 'ЩИТ', UA))
    print('2:', trithemius('КРИПТОГРАФІЯ', 2, 3, UA))
    cipher = 'RIJVS UYVJN'
    key = find_key(cipher, 'HELLO', 3, EN)
    print('3а:', key)
    print('3б:', vigenere(cipher, key, EN, True))


def main():
    while True:
        print('\n1. Шифрування Віженера')
        print('2. Розшифрування Віженера')
        print('3. Шифрування Тритеміуса')
        print('4. Розшифрування Тритеміуса')
        print('5. Криптоаналіз Віженера (відновлення ключа та відкритого тексту)')
        print('6. Контрольні приклади')
        print('0. Вихід')
        choice = input('Ваш вибір: ').strip()
        if choice == '0':
            break
        if choice == '6':
            examples()
            continue
        if choice not in ('1', '2', '3', '4', '5'):
            print('Невідомий пункт меню')
            continue
        lang = input('Алфавіт (1 — український, 2 — англійський): ').strip()
        if lang not in ('1', '2'):
            print('Неправильний вибір алфавіту')
            continue
        alphabet = UA if lang == '1' else EN
        try:
            text = input('Введіть текст: ').strip()
            if choice in ('1', '2'):
                key = input('Ключ: ').strip()
                print('Результат:', vigenere(text, key, alphabet, choice == '2'))
            elif choice in ('3', '4'):
                a = int(input('A = '))
                b = int(input('B = '))
                print('Результат:', trithemius(text, a, b, alphabet, choice == '4'))
            else:
                known = input('Відомий початок відкритого тексту: ')
                length = int(input('Довжина ключа: '))
                key = find_key(text, known, length, alphabet)
                print('Ключ:', key)
                print('Відкритий текст:', vigenere(text, key, alphabet, True))
        except ValueError as e:
            print('Помилка:', e)


if __name__ == '__main__':
    main()