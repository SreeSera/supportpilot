class Ticket:
    def __init__(self, id, customer, message, status):
        self.id = id
        self.customer = customer
        self.message = message
        self.status = status

    def __str__(self):
        return f"#{self.id} {self.status} {self.customer}: {self.message}"
    def to_dict(self):
        return {
            'id':self.id,
            'customer': self.customer,
            'message' : self.message,
            'status': self.status
        }

import json

with open("sample_data/tickets.json", encoding="utf-8") as f:
  tickets = json.load(f)

for ticket in tickets:
  if ticket.get('status','').lower()=='open':
    print(f"#{ticket['id']} {ticket['customer']}: {ticket['message']}")

next_id = max(t['id'] for t in tickets) + 1
new_ticket = Ticket(next_id, 'Sree', 'Delay in delivery', 'open')
tickets.append(new_ticket.to_dict())
with open('sample_data/tickets.json', 'w', encoding='utf-8') as f:
    json.dump(tickets, f, indent=2)