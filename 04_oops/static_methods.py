# static_method -- does not take self parameter as input 
from datetime import datetime
class Calender:
    def __init__(self) -> None:
        self.events = []

    def add_event(self, event_name):
        self.events.append(event_name)

    def display_events(self):
        print(f"Events = {self.events}")

    @staticmethod
    def is_weekend(date: datetime):
        if date.weekday() > 4:
            print("It is a weekend")
        else:
            print("It is a weekday")


obj1 = Calender()
obj1.add_event("party")
obj1.add_event("dsa")
obj1.add_event("coding")
obj1.display_events()

current_date = datetime.now()
Calender.is_weekend(current_date)


### Quick Notes on What's in This Snippet
# Class & instance methods (`__init__`, `add_event`, `display_events`):** Operate on `self.events` for an instance (`obj1`)
# Static method (`@staticmethod` `is_weekend`):** Does not take `self` or access instance attributes; it takes a `datetime` object and checks if `weekday() > 4` (Saturday/Sunday)
# Note on imports & spelling:** `datetime` is used in the snippet (so `from datetime import datetime` or `import datetime` is needed above it), and the class is spelled `Calender` in the code[cite: 1].

