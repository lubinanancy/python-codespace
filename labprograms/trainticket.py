class TrainBooking:
def_init_(self,source,destination,available_seats,berth_types,time_slots):
self.source=source
self.destination=destination
self.available_seats=available_seats
self.berth_types=berth_types
self.time_slots=time_slots
def book_ticket(self,num_tickets,berth_choice,time_choice):
try:
 if num/_tickets<=0 or num_tickets>self.available_seats:
        raise ValueError("invalid ticket quantity.")
    if not(1<=berth_choice<=len(self.berth_types))or not(1<=time_choice<=len(self.time_slots)):
        raise ValueError("invalid berth or time choice,")
    self.available_seats_=num_tickets
    print(f"booking details:{self.source}to {self.distination}\n"
          f" berth type:
          {self.berth_types[berth_choice-1]}\n time slot

    