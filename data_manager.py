class DataManager:

    def __init__(self, data=None):
        if data is None:
            self.data = {}
        else:
            self.data = data

    @staticmethod
    def validate_str(value):
        if not isinstance(value, str):
            raise TypeError('Не является строкой')
        if not value.strip():
            raise ValueError('Пустая строка')
        return value.strip()

    def add_data(self, key, value):
        key = self.validate_str(key)
        value = self.validate_str(value)
        if key in self.data:
            raise ValueError(f'Добавление невозможно, {key} - уже содержится в словаре')
        self.data[key] = value

    def remove_data(self, key):
        key = self.validate_str(key)
        return self.data.pop(key)

    def search_data(self, key):
        key = self.validate_str(key)
        return self.data.get(key)

    def edit_data(self, key, new_value):
        key = self.validate_str(key)
        new_value = self.validate_str(new_value)
        if key not in self.data:
            raise ValueError(f'Изменение невозможно, {key} - не содержится в словаре')
        self.data[key] = new_value

    def load_data(self):
        pass
        # TODO

    def unload_data(self):
        pass
        # TODO
