from code import interact
from tarfile import data_filter
from copy import deepcopy
from game_loto import Card
from game_loto import BotPlayer
from game_loto import Player
from game_loto import HumanPlayer
from game_loto import LotoGame
from game_loto import main

def test_card_has_tree_columns_and_nine_cells():
    card = Card()

    assert len(card.card) == 3                          # проверка строк
    assert all(len(row) == 9 for row in card.card)      # проверка колонок

def test_card_sort():
    card = Card()

    for row in card.card:
        line = []
        for cell in row:
            if cell is not None:
                line.append(cell)
        assert line == sorted(line)

def test_card_has_number():
    card = Card()

    true_number = card.random_numbers[0]            # берем 1 рандомное число из карточки
    false_number = 0                                # число которого нет в карточке

    assert card.check_card_number(true_number) is True
    assert card.check_card_number(false_number) is False


def test_5_count_in_row():
    card = Card()

    for row in card.card:
        count = 0
        for cell in row:
            if cell is not None:
                count += 1
        assert count == 5


def test_range_1_90():
    card = Card()

    for row in card.card:
        for number in row:
            if number is not None:
                assert 1 <= number <= 90

def test_card_numbers_are_unique():
    card = Card()
    numbers = []
    for row in card.card:
        for number in row:
            if number is not None:
                numbers.append(number)
    assert len(numbers) == 15
    assert len(numbers) == len(set(numbers))

def test_card_number_is_marked():
    card = Card()
    true_number = card.random_numbers[0]
    false_number = 0

    assert card.add_number(true_number) is True
    assert true_number in card.del_numbers

    assert card.add_number(false_number) is False
    assert false_number not in card.del_numbers

def test_is_complete():
    card = Card()
    assert card.is_complete() is False

    one_number = card.random_numbers[0]
    card.add_number(one_number)
    assert card.is_complete() is False

    for number in card.random_numbers:
        card.add_number(number)
    assert card.is_complete() is True


def test_bot_choose_action():
    bot = BotPlayer('bot')
    zero_number = 0
    number = bot.player_card.random_numbers[0]
    assert bot.choose_action(number) is True
    assert bot.choose_action(zero_number) is False


def test_human_choose_action(monkeypatch):
    human = HumanPlayer('human')
    def fake_input(*args):
        return 'да'
    monkeypatch.setattr('builtins.input', fake_input)
    assert human.choose_action(10) is True

def test_human_action_2(monkeypatch):
    human = HumanPlayer('human')
    answers = iter(['x', 'да'])
    def fake_input_2(*args):
        return next(answers)
    monkeypatch.setattr('builtins.input', fake_input_2)
    assert human.choose_action(10) is True

def test_human_action_3(monkeypatch):
    human = HumanPlayer('human')
    answers = iter(['x', 'нет'])
    def fake_input_3(*args):
        return next(answers)
    monkeypatch.setattr('builtins.input', fake_input_3)
    assert human.choose_action(10) is False

def test_numbers_1_90():
    human = HumanPlayer('human')
    bot = BotPlayer('bot')
    game = LotoGame(human, bot)
    test_numbers = []
    true_numbers = list(range(1, 91))
    for _ in range(90):
        number = game.get_number()
        test_numbers.append(number)
    assert sorted(test_numbers) == true_numbers

def test_show_card(capsys):
    card = Card()
    number = card.random_numbers[0]

    card.show_card()
    before = capsys.readouterr().out

    card.add_number(number)
    card.show_card()
    after = capsys.readouterr().out
    assert f'{number:>3} ' in before
    assert '  - ' in after

def test_main(monkeypatch, capsys):
    # Автоматически вводим имя, не ждём клавиатуру
    monkeypatch.setattr("builtins.input", lambda *args: "human")

    # Заставляем игру вытянуть число 1
    monkeypatch.setattr(LotoGame, "get_number", lambda self: 1)

    monkeypatch.setattr(
        LotoGame,
        "get_number",
        lambda self: self.bot_player.player_card.random_numbers[0])

    # Человек выбирает противоположное тому, что нужно для его карточки
    def wrong_action(self, number):
        return not self.player_card.check_card_number(number)

    monkeypatch.setattr(HumanPlayer, "choose_action", wrong_action)

    main()

    output = capsys.readouterr().out
    assert "проиграл" in output

def test_main_2(monkeypatch, capsys):
    # Автоматически вводим имя, не ждём клавиатуру
    monkeypatch.setattr("builtins.input", lambda *args: "human")

    # Заставляем игру вытянуть число 1
    monkeypatch.setattr(LotoGame, "get_number", lambda self: 1)

    # Фиксируем ответ бота, чтобы его случайная карточка не влияла на сценарий
    monkeypatch.setattr(BotPlayer, "choose_action", lambda self, number: False)

    # Человек выбирает противоположное тому, что нужно для его карточки
    def wrong_action(self, number):
        return not self.player_card.check_card_number(number)

    monkeypatch.setattr(HumanPlayer, "choose_action", wrong_action)

    main()

    output = capsys.readouterr().out
    assert "проиграл" in output


def test_player_str():
    player = Player('Сава')
    assert str(player) == 'Игрок: Сава'


def test_player_equality():
    player_1 = Player('Аня')
    player_2 = Player('Аня')
    player_3 = Player('Гена')

    assert player_1 == player_2
    assert player_1 != player_3

def test_str_card():
    card = Card()
    one = card.random_numbers[0]
    text = str(card)
    assert f'{one:>3}' in text

def test_str_card_after_marked():
    card = Card()
    number = card.random_numbers[0]
    card.add_number(number)
    text = str(card)
    assert '  -' in text

def test_card_equality():
    card_1 = Card()
    card_2 = deepcopy(card_1)
    assert card_1 == card_2
    number = card_1.random_numbers[0]
    card_1.add_number(number)
    assert card_1 != card_2

def test_loto_game_str():
    human = HumanPlayer('Сава')
    bot = BotPlayer('bot')
    game = LotoGame(human, bot)
    text = str(game)
    assert human.name in text
    assert bot.name in text

def test_players_str():
    human = HumanPlayer('human')
    bot = BotPlayer('bot')
    assert str(human) == 'Игрок: human'
    assert str(bot) == 'Игрок: bot'

def test_names_players():
    human_1 = HumanPlayer('human')
    human_2 = HumanPlayer('human')
    human_3 = HumanPlayer('mark')
    bot_1 = BotPlayer('bot')
    bot_2 = BotPlayer('bot')
    bot_3 = BotPlayer('ne_bot')
    assert human_1 == human_2
    assert bot_1 == bot_2
    assert human_1 != human_3
    assert bot_1 != bot_3

def test_games_eq():
    game1 = LotoGame(HumanPlayer('human'), BotPlayer('bot'))
    bot_2 = BotPlayer('nebot')
    game2 = deepcopy(game1)
    assert game1 == game2
    game2.bot_player = bot_2
    assert game1 != game2

def test_games_eq_2():
    game1 = LotoGame(HumanPlayer('human'), BotPlayer('bot'))
    game2 = deepcopy(game1)
    game1.get_number()
    assert game1 != game2

def test_loto_game_different_human():
    game1 = LotoGame(HumanPlayer('human'), BotPlayer('bot'))
    game2 = deepcopy(game1)
    game2.human_player = HumanPlayer('no_human')
    assert game1 != game2

def test_card_equality_different_rows():
    card = Card()
    card_2 = deepcopy(card)
    card_2.card[0], card_2.card[1] = card_2.card[1], card_2.card[0]
    assert card != card_2

def test_card_number_in_card():
    card = Card()
    number = card.random_numbers[0]
    assert number in card
    number_2 = 0
    assert number_2 not in card





