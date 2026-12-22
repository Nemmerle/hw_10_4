from data_manager import DataManager, MusicManager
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


print('\n#2\n')


def music_data_manager(data, choice):
    if choice == '1':
        data.print_data()
    elif choice == '2':
        band = input('Введите группу: ').strip().title()
        album = input('Введите альбом: ').strip().title()

        _band, _album = data.add_data(band, album)
        print(f'Успешно добавлено: {_band} - {_album} ')
    elif choice == '3':
        band = input('Введите группу: ').strip().title()
        pop = data.remove_data(band)

        print(f'Успешно удалено: {band} - {pop}')
    elif choice == '4':
        band = input('Введите группу: ').strip().title()
        albums = data.search_data(band)

        if albums is None:
            print(f'{band} не найдена')
        else:
            print(f'Альбомы: {albums}')
    elif choice == '5':
        band = input('Введите группу: ').strip().title()
        old_album = input('Старый альбом: ').strip().title()
        new_album = input('Новый альбом: ').strip().title()

        data.edit_data(band, old_album, new_album)
        print('Данные успешно изменены')
    elif choice == '6':
        band = input('Введите группу: ').strip().title()
        data.clear(band)
        print(f'Список альбомов для {band} очищен')
    elif choice == '7':
        data.unload_data()
        print('Данные сохранены')
    elif choice == '8':
        data.load_data()
        print('Данные загружены')
    else:
        print('Неизвестная команда')


if __name__ == '__main__':
    music = MusicManager(PickleManager(), r'music.pkl')

    while True:
        user_choice_2 = input(
            '\nВыберите действие:'
            '\n\t1 - Отобразить данные'
            '\n\t2 - Добавить группу - альбом в словарь'
            '\n\t3 - Удалить группа - альбомы из словаря'
            '\n\t4 - Отобразить список альбомов для группы'
            '\n\t5 - Отредактировать значение альбома для группы'
            '\n\t6 - Удалить список альбомов для группы'
            '\n\t7 - Сохранить данные в файл'
            '\n\t8 - Загрузить данные из файла'
            '\n\tq - Остановка программы\n: '
        ).strip().lower()

        if user_choice_2 == 'q':
            print('Программа завершена')
            break

        try:
            music_data_manager(music, user_choice_2)
        except ValueError as err:
            print(f'Ошибка: {err}')
        except KeyError as err:
            print(f'Ошибка: {err}')
