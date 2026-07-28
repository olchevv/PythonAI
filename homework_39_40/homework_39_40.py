# Homework 39-40
# Завдання 1
# Є словник з курсами валют, де ключ – назва валюти,
# значення – курс до гривні. Користувач вводить назву валюти,
# суму та назву нової валюти, в яку треба перевести суму.
# Підказка 1: для того щоб перевести, скажімо, 10 доларів у
# євро, спочатку треба перевести 10 доларів у гривні, після чого
# гривні переводити у євро.
# Підказка 2: щоб можна було переводити долари у
# гривні(або гривні у долари), потрібно щоб у словнику була
# інформація скільки гривень в 1 гривні
# Завдання 2
# Напишіть функцію, яка отримує 2 множини з іменами
# працівників, які працюють в офісі та віддалено. Виведіть на
# екран:
#  Імена усіх працівників
#  Імена працівників, які працюють і в офісі, і віддалено
#  Відсоток працівників, які працюють і в офісі, і
# віддалено
#
# 1
currency = {
    "euro" : 50.50,
    "dollar" : 47,
    "zl" : 12
}
uah = amount * rates[from_currency]
result = uah / rates[to_currency]



2
on_site_workers={"Olena", "Maksym", "Oleh", "Maria", "Tetiana"}
remote_workers={"Maksym", "Oleh", "Sofia", "Oleksandr", "Dmytro"}

def main(s1, s2):
    all_workers = s1 | s2
    work_both = s1 & s2
    percentage_of_both = (len(work_both) * 100) / (len(all_workers))

    return all_workers, work_both, percentage_of_both

all_w, both, percentage = main(on_site_workers, remote_workers)

print(f"All workers: {all_w},\nThose who work both - remotely and on site: {both},\nPercentage of them: {percentage}")
