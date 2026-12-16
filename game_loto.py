import random
import numpy as np

class Card:
    def __init__(self,):
        self.card = [[None] * 9 for _ in range(3)]                          # создаем таблицу 3 на 9 и заполняем None
        self.random_numbers = random.sample(range(1, 91), 15)            # генерируем 90 чисел и берем 15 случайных
        self.del_numbers = set()                                            # создаем множество в которое будем складывать вычеркнутые числа
        for i in range(3):                                                  # создаем цикл для 3 строк
            row_numbers = self.random_numbers[i * 5 : (i + 1) * 5]          # извлекаем по 5 чисел на строку
            row_numbers.sort()                                              # сортируем числа по возврастанию
            columns = random.sample(range(9), 5)                         # выбираем 5 случаный колонок для 5ти чисел
            columns.sort()                                                  # сортируем колонки

            for number, column in zip(row_numbers, columns):   # проходим циклом по парам чисел и колонок
                self.card[i][column] = number                               # вставляем число в колонку

    def check_card_number(self, number):                                    # проверяем тщьукф в карточке
        for row in self.card:                                               # проходим по строкам карты
            for cell in row:                                                # проходим по колонкам
                if cell == number:                                          # если клетка == числу
                    return True                                             # возвращаем true
        return False

    #NEW
    def __contains__(self, number):
        return self.check_card_number(number)



    def add_number(self, number):                                           # добовляем число в карту
        if self.check_card_number(number):                                  # если нашли место
            self.del_numbers.add(number)
            return True
        return False

    def is_complete(self):
        if len(self.del_numbers) == len(self.random_numbers):
            return True
        return False


    def show_card(self):
        print(f'-----------------------------------')
        for row in self.card:
            for cell in row:
                if cell is None:
                    shown = ' '
                elif cell in self.del_numbers:
                    shown = '-'
                else:
                    shown = cell
                print(f'{shown:>3}', end=" ")
            print()
        print(f'-----------------------------------')

    #NEW
    def __str__(self):
        rows = []
        for row in self.card:
            columns = []
            for cell in row:
                if cell is None:
                    shown = ' '
                elif cell in self.del_numbers:
                    shown = '-'
                else:
                    shown = cell
                columns.append(f'{shown:>3}')
            rows.append(' '.join(columns))
        return '\n'.join(rows)

    #NEW
    def __eq__(self, other):
        return self.card == other.card and self.del_numbers == other.del_numbers


class Player:
    def __init__(self, name):
        self.name = name
        self.player_card = Card()

    #NEW
    def __str__(self):
        return f'Игрок: {self.name}'

    #NEW
    def __eq__(self, other):
        return self.name == other.name


class HumanPlayer(Player):
    def choose_action(self, number):
        print(f'Выпало число: {number}')
        while True:
            action = input(f'Зачеркнуть выпавшее число? Напишите: да/нет.  ')
            if action == 'да':
               return True

            elif action == 'нет':
                return False

            else:
                print('Недопустимый знак')

class BotPlayer(Player):
    def choose_action(self, number):
        return self.player_card.check_card_number(number)


class LotoGame():
    def __init__(self, human_player, bot_player):
        self.human_player = human_player
        self.bot_player = bot_player
        self.numbers = list(range(1, 91))
        random.shuffle(self.numbers)

    def get_number(self):
        return self.numbers.pop()

    #NEW
    def __str__(self):
        return f'{self.human_player.name} and {self.bot_player.name}'

    #NEW
    def __eq__(self, other):
        return self.human_player == other.human_player and self.numbers == other.numbers and self.bot_player == other.bot_player


def main():
    name = input('Введите ваше имя: ')                                                          # имя игрока
    human_player = HumanPlayer(name)                                                            # объявляем игрка
    bot_player = BotPlayer('Бот')                                                               # объявляем бота

    game = LotoGame(human_player, bot_player)                                                   # объявляем игру
    while True:
        number = game.get_number()                                                              # извлекаем боченок
        print(f'Выпало число: {number}')
        action = bot_player.choose_action(number)                                               # получаем ответ бота
        if action == True:                                                                      # если ответ бота да
            bot_player.player_card.add_number(number)                                           # вчеркиваем число
        else:                                                                                   # иначе
            print('Пропуск')                                                                    # пропускаем

        has_number = human_player.player_card.check_card_number(number)

        print(f'Карта игрока: {bot_player.name}')
        bot_player.player_card.show_card()
        print()
        print()
        print()
        print(f'Карта игрока: {human_player.name}')
        human_player.player_card.show_card()

        action_human = human_player.choose_action(number)                                       # человек делает выбор

        if action_human != has_number:                                                          # если числа в карте нет
            print(f'Игрок {human_player.name} проиграл, игра окончена.')                        # проигрыш
            print(f'Победил: {bot_player.name}')
            break

        elif action_human:                                                                      # если человек выбрал вычеркнуть
            human_player.player_card.add_number(number)                                         # вычеркиваем число

        else:
            print('пропускаем')

        human_complete = human_player.player_card.is_complete()                                 # проверяем корточки
        bot_complete = bot_player.player_card.is_complete()

        if bot_complete and human_complete:
            print('Ничья, игра окончена!')

        elif bot_complete:
            print(f'Игра окончена, победил {bot_player.name}')

        elif human_complete:
            print(f'Игра окончена, победил {human_player.name}')

        else:
            continue
        print()
        print()
        print()
        print()
        bot_player.player_card.show_card()
        human_player.player_card.show_card()
        break

if __name__ == '__main__':
    main()