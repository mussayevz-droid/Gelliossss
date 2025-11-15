
import random

def random_event(player):
    event = random.randint(1, 10)

    if event <= 2:
        print("О нет! Вы упали в ловушку... Игра окончена.")
        player.alive = False
    elif event <= 4:
        print("Вы нашли фонарь! Теперь вы видите ловушки. Следующий шаг будет безопасным.")
        player.has_lantern = True
        player.steps += 1
    else:
        print("Вы осторожно идёте дальше...")
        player.steps += 1