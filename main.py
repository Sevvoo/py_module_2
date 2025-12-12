import json
import os
from my_functions import process_number, translate_text, compare_absolute_values

DATA_FILE = 'MyData.json'


def read_data_from_file():

    try:
        if not os.path.exists(DATA_FILE):
            return None
        
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not all(key in data for key in ['a', 'b', 'c', 'lang']):
            return None
        
        a = float(data['a'])
        b = float(data['b'])
        c = float(data['c'])
        lang = data['lang']
        
        return a, b, c, lang
    
    except (json.JSONDecodeError, ValueError, KeyError):
        return None


def write_data_to_file(a, b, c, lang):

    data = {
        'a': a,
        'b': b,
        'c': c,
        'lang': lang
    }
    
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def input_and_save_data():

    input_text = translate_text('input_numbers', 'uk')
    numbers_input = input(input_text)
    
    try:
        numbers = numbers_input.split()
        if len(numbers) != 3:
            raise ValueError
        
        a, b, c = float(numbers[0]), float(numbers[1]), float(numbers[2])
    except ValueError:
        print("Помилка: Введіть три числа через пробіл")
        return False
    
    lang_text = translate_text('input_language', 'uk')
    lang = input(lang_text).strip().lower()
    
    write_data_to_file(a, b, c, lang)
    
    print(f"{translate_text('data_saved', 'uk')} {DATA_FILE}")
    
    return True


def process_and_display_results(a, b, c, lang):

    print(translate_text('language', lang))
    
    print(f"{translate_text('three_numbers', lang)} {int(a)} {int(b)} {int(c)}")
    
    print(translate_text('task_description', lang))
    
    result_a = process_number(a)
    result_b = process_number(b)
    result_c = process_number(c)
    
    print(f"{int(result_a)} {int(result_b)} {int(result_c)}")
    
    comparison = compare_absolute_values(result_a, result_b, result_c)
    print(comparison)


def main():

    data = read_data_from_file()
    
    if data is None:
        input_and_save_data()
    else:
        a, b, c, lang = data
        process_and_display_results(a, b, c, lang)


if __name__ == "__main__":
    main()
