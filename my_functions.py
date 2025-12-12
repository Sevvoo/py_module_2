def process_number(num):
 
    if num > 0:
        return num ** 2
    else:
        return num


def translate_text(key, lang='uk'):

    translations = {
        'language': {
            'uk': 'Мова: Українська',
            'en': 'Language: English'
        },
        'input_numbers': {
            'uk': 'Введіть три числа a, b, c: ',
            'en': 'Enter three numbers a, b, c: '
        },
        'input_language': {
            'uk': 'Введіть мову інтерфейсу: ',
            'en': 'Enter interface language: '
        },
        'data_saved': {
            'uk': 'Дані збережено в файл',
            'en': 'Data saved to file'
        },
        'three_numbers': {
            'uk': 'Три числа a, b, c:',
            'en': 'Three numbers a, b, c:'
        },
        'task_description': {
            'uk': 'Додатні возвести в квадрат, а від\'ємні залишити без змін, порівняти модулі отриманих чисел.',
            'en': 'Square positive numbers, leave negative ones unchanged, compare absolute values of the results.'
        },
        'invalid_data': {
            'uk': 'Некоректні дані в файлі',
            'en': 'Invalid data in file'
        }
    }
    
    if lang not in ['uk', 'en']:
        lang = 'uk'
    
    return translations.get(key, {}).get(lang, translations.get(key, {}).get('uk', ''))


def compare_absolute_values(a, b, c):

    abs_a, abs_b, abs_c = abs(a), abs(b), abs(c)
    
    result_parts = []
    
    if abs_a == abs_b and abs_b == abs_c:
        return f"|{a}| = |{b}| = |{c}|"
    elif abs_a == abs_b:
        if abs_a < abs_c:
            return f"|{a}| = |{b}| < |{c}|"
        else:
            return f"|{a}| = |{b}| > |{c}|"
    elif abs_a == abs_c:
        if abs_a < abs_b:
            return f"|{a}| = |{c}| < |{b}|"
        else:
            return f"|{a}| = |{c}| > |{b}|"
    elif abs_b == abs_c:
        if abs_b < abs_a:
            return f"|{b}| = |{c}| < |{a}|"
        else:
            return f"|{b}| = |{c}| > |{a}|"
    else:
        values = [(abs_a, a), (abs_b, b), (abs_c, c)]
        values.sort(key=lambda x: x[0])
        
        return f"|{values[0][1]}| < |{values[1][1]}| < |{values[2][1]}|"
