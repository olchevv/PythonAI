
import random
import json

filename = "homework_59-60.json"

results = {
    "wins": 0,
    "losses": 0
}

def start_game(results):
    number = random.randint(1,100)
    count = 0
    while True:
          guess = int(input("Enter any number from 1 to 100"))
          count += 1
          if guess > number:
             print("You guessed too high")

          elif guess < number:
               print("You guessed too low")

          else:
              if count > 5:
                  print("Computer won")
                  results["losses"]+=1
              else:
                  print("You won")
                  results["wins"]+=1
              break

    return results

def show_results(results):

    print(f"Wins: {results['wins']}\nLosses: {results['losses']}")

def save_results(results):
    with open(filename, "w") as file:
        json.dump(results, file)

def load_results():
     try:
        with open(filename, "r") as file:
            return json.load(file)
     except FileNotFoundError:
         return {"wins": 0, "losses": 0}


def main():

    results = load_results()


    while True:
        choice = str(input("Choose your option: 1 - start game\n"
                           "2 - show results\n"
                           "3 - save results\n"
                           "4 - load results\n"))
        match choice:
            case "1":
                start_game(results)
            case "2":
                show_results(results)
            case "3":
                save_results(results)
            case "4":
                load_results()

print("Let's play against the computer")
main()
