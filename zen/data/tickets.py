from zen.models import Ticket

TICKETS = [
    Ticket(
        ticket_id="ZEN-001",
        subject="Summer camp registration payment failed",
        body="I tried to pay for our daughter\'s summer camp registration, but the transaction keeps failing. It says the card was declined even though the bank approved it.",
        vertical="summer camps",
    ),
    Ticket(
        ticket_id="ZEN-002",
        subject="Need to cancel due to allergy concerns",
        body="My child has severe nut allergies and I need to cancel the remaining camp sessions. Please confirm whether we can get a refund.",
        vertical="summer camps",
    ),
    Ticket(
        ticket_id="ZEN-003",
        subject="When does registration open for the next session?",
        body="I am interested in signing up for the August camp and want to know when registration opens and how to reserve a place.",
        vertical="summer camps",
    ),
    Ticket(
        ticket_id="ZEN-004",
        subject="Allergy accommodations question",
        body="Can you please tell me what food allergy accommodations are available at your summer camp? My child is gluten and dairy sensitive.",
        vertical="summer camps",
    ),
    Ticket(
        ticket_id="ZEN-005",
        subject="Greek house dues billing issue",
        body="I was charged twice for this term's fraternity dues. Can someone review my billing statement and correct the mistake?",
        vertical="greek life",
    ),
    Ticket(
        ticket_id="ZEN-006",
        subject="Event approval timeline needed",
        body="Our sorority event is planned for next month and I need to know how long approval takes so we can secure the venue.",
        vertical="greek life",
    ),
    Ticket(
        ticket_id="ZEN-007",
        subject="Housing maintenance request",
        body="The heating in our chapter house is malfunctioning again. Please route this to maintenance immediately.",
        vertical="greek life",
    ),
    Ticket(
        ticket_id="ZEN-008",
        subject="New member registration instructions",
        body="I want to join the fraternity and need help understanding the membership registration process and required paperwork.",
        vertical="greek life",
    ),
    Ticket(
        ticket_id="ZEN-009",
        subject="Boarding reservation for pet this weekend",
        body="I need to book boarding for my dog from Friday through Monday. Please confirm availability and whether his vaccinations are up to date in your records.",
        vertical="pet care",
    ),
    Ticket(
        ticket_id="ZEN-010",
        subject="Need updated vaccination record",
        body="I submitted my cat\'s vaccination paperwork last week but haven\'t received confirmation. Can you verify if the record was received?",
        vertical="pet care",
    ),
    Ticket(
        ticket_id="ZEN-011",
        subject="Billing question about boarding invoice",
        body="The invoice for my pet\'s boarding stay looks higher than expected. Can someone explain the extra charges?",
        vertical="pet care",
    ),
    Ticket(
        ticket_id="ZEN-012",
        subject="Cancel reservation due to travel change",
        body="My travel plans changed and I need to cancel the boarding reservation. Will I be charged a cancellation fee?",
        vertical="pet care",
    ),
    Ticket(
        ticket_id="ZEN-013",
        subject="Donation receipt missing",
        body="I made a donation last week but never received a receipt for tax purposes. Can you send me the donation acknowledgement?",
        vertical="nonprofits",
    ),
    Ticket(
        ticket_id="ZEN-014",
        subject="Membership renewal deadline question",
        body="I want to renew my nonprofit membership but can\'t find the deadline on the website. Please let me know the renewal window.",
        vertical="nonprofits",
    ),
    Ticket(
        ticket_id="ZEN-015",
        subject="Problem registering for upcoming fundraising event",
        body="I tried to register for the fundraiser but the form submission failed. Can someone help me complete the event registration?",
        vertical="nonprofits",
    ),
    Ticket(
        ticket_id="ZEN-016",
        subject="Donation acknowledgement has wrong name",
        body="The donation acknowledgement email was addressed to the wrong donor name. How can this be corrected?",
        vertical="nonprofits",
    ),
]
