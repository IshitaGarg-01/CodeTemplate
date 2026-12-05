"""
Vending Machine is a machine with multiple products displayed, user can select an product. Machine will have product to slot mapping, product has a cost that user will have to pay to get the product dispense from the slot.

Primary Requirement:
- Above

Error:
- If product count == 0, raise error while selecting
- Handle transaction failure
- Handle insufficient balance

Scope:
- Thread safe dispense one by one
- Different payment methods
- Different product types

class design:

VendingMachine:
- VendingMachineState
- Inventory
- display_products()
- set_state()

DisplayProductState
ProductSelectedState
TransactionInProgressState
DispensingState

Inventory
- slots
- Register_slot(slotId, productId)
- add_product(slotId, count)
- dispense(slotId)

Slot
- Id
- ProductId
- Capacity
- Count

Product
- id
- name
- price

TransactionStrategy
- process

UPITransactionStrategy
VendikenTokenStrategy

"""