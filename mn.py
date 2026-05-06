import requests as rq


def convert_cur(amount, from_cur, to_cur):
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{from_cur}"

        resp = rq.get(url, timeout=5)

        resp.raise_for_status()

        data = resp.json()

        if to_cur not in data['rates']:
            return None

        return amount * data['rates'][to_cur]

    except:
        print('Ошибка')
        return None


amount = float(input('Говори сумму: '))

from_cur = input('Откуда: ').upper()

to_cur = input('Куда: ').upper()

res = convert_cur(amount, from_cur, to_cur)

if res is not None:
    print(f'{amount} {from_cur} = {res:.2f} {to_cur}')

else:
    print('Хуйня произошла')