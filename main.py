from data_manager import DataManager
from pickle_manager import PickleManager

# 1

print('\n#1\n')


def cities_data_manger(data, choice):
    if choice == '1':
        data.print_data()
    elif choice == '2':
        country = input('Введите страну: ').strip().capitalize()
        capital = input('Введите столицу: ').strip().capitalize()

        _country, _capital = data.add_data(country, capital)
        print(f'Успешно добавлено: {_country} - {_capital} ')
    elif choice == '3':
        country = input('Введите страну: ').strip().capitalize()
        pop = data.remove_data(country)

        print(f'Успешно удалено: {country} - {pop}')
    elif choice == '4':
        country = input('Введите страну: ').strip().capitalize()
        capital = data.search_data(country)

        print(f'Столица: {capital}')
    elif choice == '5':
        country = input('Введите страну: ').strip().capitalize()
        capital = input('Новая столица: ').strip().capitalize()

        data.edit_data(country, capital)
        print('Данные успешно изменены')
    elif choice == '6':
        data.unload_data()
        print('Данные сохранены')
    elif choice == '7':
        data.load_data()
        print('Данные загружены')


if __name__ == '__main__':
    cities = DataManager(PickleManager(), r'cities.pkl')

    while True:
        user_choice_1 = input(
            '\nВыберите действие:'
            '\n\t1 - Отобразить данные'
            '\n\t2 - Добавить пару страна-столица в словарь'
            '\n\t3 - Удалить пару страна-столица из словаря'
            '\n\t4 - Отобразить значение столицы для страны'
            '\n\t5 - Отредактировать значение столицы'
            '\n\t6 - Сохранить данные в файл'
            '\n\t7 - Загрузить данные из файла'
            '\n\tq - Остановка программы\n: '
        ).strip()

        if user_choice_1 == 'q':
            print('Программа завершена')
            break

        try:
            cities_data_manger(cities, user_choice_1)
        except ValueError as err:
            print(f'Ошибка: {err}')
        except KeyError as err:
            print(f'Ошибка: {err}')


