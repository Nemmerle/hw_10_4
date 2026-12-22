from functools import wraps


def validate_str(func):
    @wraps(func)
    def wrapper(self, *args):
        cleaned_args = []
        for arg in args:
            if not isinstance(arg, str):
                raise TypeError('Не является строкой')
            if not arg.strip():
                raise ValueError('Пустая строка')
            cleaned_args.append(arg.strip())

        return func(self, *cleaned_args)

    return wrapper


class DataManager:

    def __init__(self, filemanager, filename):
        self.filemanager = filemanager
        self.filename = filename
        self.data = {}

    @validate_str
    def add_data(self, key, value):
        if key in self.data:
            raise ValueError(f'Добавление невозможно, {key} - уже содержится в словаре')
        self.data[key] = value
        return key, value

    @validate_str
    def remove_data(self, key):
        return self.data.pop(key)

    @validate_str
    def search_data(self, key):
        return self.data.get(key)

    @validate_str
    def edit_data(self, key, new_value):
        if key not in self.data:
            raise KeyError(f'Изменение невозможно, {key} - не содержится в словаре')
        self.data[key] = new_value

    def print_data(self):
        if not self.data:
            print('Словарь пуст')
            return
        for k, v in self.data.items():
            print(f'{k}: {v}')

    def load_data(self):
        data = self.filemanager.get_data_from_file(self.filename)
        if data is None:
            raise ValueError('Ошибка данных')
        self.data = data

    def unload_data(self):
        self.filemanager.save_data_to_file(self.filename, self.data)


class MusicManager(DataManager):

    @validate_str
    def add_data(self, band, album):
        if band in self.data:
            if album in self.data[band]:
                raise ValueError('Альбом уже находится в списке')
            self.data[band].append(album)
        else:
            self.data[band] = [album]
        return band, album

    @validate_str
    def edit_data(self, band, old_album, new_album):
        if new_album in self.data[band]:
            raise ValueError('Альбом уже находится в списке')
        idx = self.data[band].index(old_album)
        self.data[band][idx] = new_album

    @validate_str
    def clear(self, band):
        self.data[band].clear()

    def print_data(self):
        if not self.data:
            print('Словарь пуст')
            return
        for band, album_list in self.data.items():
            print(band)
            for album in album_list:
                print(f'\t{album}')
