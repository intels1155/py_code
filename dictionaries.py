'''
Работа со словарями
'''
#массив ключей
fragrance_keys = ['name', 'brand', 'year', 'price']
#массивы значений
fragrances = [
    ['Freedomland', 'Mandarina Duck', 2020, 3800],
    ['Graphite', 'Montana', 2011, 8500],
    ['Fantomas', 'Nasomatto', 2021, 17400]
]

'''
#преобразование в массив словарей
fragrance_list = []
for fragrance in fragrances:
    fragrance_dict = dict(zip(fragrance_keys, fragrance))
    fragrance_list.append(fragrance_dict)

print(fragrance_list)
'''

print('Преобразование во вложенный словарь')
fragrance_dict = {}

for i, fragrance in enumerate(fragrances):
    #print(dict(zip(fragrance_keys, fragrance)))
    fragrance_dict[f'fragrance{i+1}'] = dict(zip(fragrance_keys, fragrance))

print(fragrance_dict)



'''
Обращение к элементам вложенного словаря
'''

fragrances = {
    'fragrance1' : {
        'name': 'Fat Electrician',
        'brand': 'Etat Libre d\'Orange',
        'year': 2020,
        'price': 14800
    },
    'fragrance2' : {
        'name': 'Graphite',
        'brand': 'Montana',
        'year': 2011,
        'price': 8500
    },
    'fragrance3' : {
        'name': 'Fantomas',
        'brand': 'Nasomatto',
        'year': 2021,
        'price': 17400
    }
}

# получить значение ключа 'brand' из вложенного словаря 'fragrance1'
print(f"Бренд {fragrances['fragrance1']['name']}: ", fragrances['fragrance1']['brand'])

# получить все значения ключей 'price' из вложенных словарей
fragrance_prices = []
for fragrance_item in fragrances:
    fragrance_prices.append(fragrances[fragrance_item]['price'])

# вывод массива полученных значений
print('Цены: ' , fragrance_prices)