import pickle


class PickleManager:
    def __init__(self, protocol=pickle.DEFAULT_PROTOCOL):
        if not isinstance(protocol, int) or isinstance(protocol, bool):
            raise TypeError('Значение протокола может быть только целым числом')
        if not 0 <= protocol <= pickle.HIGHEST_PROTOCOL:
            raise ValueError('Неверное значение протокола')
        self.protocol = protocol

    def save_data_to_file(self, filename, data):
        try:
            with open(filename, 'wb') as fs:
                pickle.dump(data, fs, protocol=self.protocol)
            print(f'Данные записаны в {filename}')
        except FileNotFoundError:
            print('Директории не существует')
        except pickle.PickleError as err:
            print(f'{type(err).__name__}: {err}')

    @staticmethod
    def get_data_from_file(filename):
        try:
            with open(filename, 'rb') as fs:
                data = pickle.load(fs)
                return data
        except FileNotFoundError:
            print(f'Файл по пути {filename} - не найден')
            return None
        except pickle.PickleError as err:
            print(f'{type(err).__name__}: {err}')
            return None
