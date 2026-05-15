import random

class Lottery:
    def buy_ticket(self):
        if random.randint(1, 10000000) == 42:
            return "You won a million kopecks!"
        else:
            return "Maybe next time"

def test():
  person = Lottery()
  assert person.buy_ticket() ==  "Maybe next time"