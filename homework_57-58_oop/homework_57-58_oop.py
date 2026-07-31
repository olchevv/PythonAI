class Passenger:
    def __init__(self, name, destination):
        self.name = name
        self.destination = destination

class Transport:
    def __init__(self, speed):
        self.speed = speed
    def move(self, destination, distance):
        time = distance/self.speed
        print(f"Your transport arrived at {destination} in {time} seconds")


class Bus(Transport):
      def __init__(self, speed, destination, capacity):
          super().__init__(speed)
          self.destination = destination
          self.capacity = capacity
          self.passengers = []
      def board_passenger(self, passenger):
          if self.capacity < 60:
              self.passengers.append(passenger)
          else:
              print("The number of passenger has reached its capacity")
      def move(self, destination, distance):
          remaining_passengers = []

          left_count = 0

          for passenger in self.passengers:
              if passenger.destination == destination:
                  print(f"{passenger.name} arrives at {destination}")
                  left_count += 1
              else:
                  remaining_passengers.append(passenger)

          self.passengers = remaining_passengers

          super().move(destination, distance)


passenger1 = Passenger("Olena", "Kyiv")
passenger2 = Passenger("olha", "Lviv")

bus1 = Bus(200, "Kyiv", 50)
bus1.board_passenger(passenger1)
bus1.board_passenger(passenger2)

for passenger in bus1.passengers:
    print(passenger.destination)

