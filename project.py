#PYTHON PRJECT - CAFE MANAGEMENT
# step1: Greeting the user
# step2: Showing menu {'pizza' :50, 'salad':30, 'burger':100, 'pop corn': 150}
# step3: note the item
# step4: check the item in our menu
#           if yes: add the cost
     
#                  Ask user for anything else
#                   If yes: note the second item
#                       check the itm in our menu
#                            Calculate total cost & display
#                    If No: End order & display cost
#            if no: display error message
import uuid

menu = {
    'main meals': {
         'pizza': 500,
         'King burger': 300,
         'pilau': 320,
         'Andazi': 25,
         'wet fry': 300,
         'Tumbukiza': 600,
         'Rice beef': 250,
         'Chips masala': 670,
    },

    'desserts': {
         'Red velvet cake': 200,
         'Black forest cake': 300,
         'ice cream all flavour': 600,
         'pudding': 157
    },

    'drinks': {
        '1L keringet pure water': 60,
        'Juice': 122,
        'coffee': 99,
        'Chai': 30,

    },

    'Snacks': {
        'pop corns': 200,
        'smokie': 45,
        'mayai': 30,
        'smocha': 75,
        
    }
}


print('Welcome to our Westgate cafe')

# Display menu
print('\nHere is our menu:')

for category, dishes in menu.items():
    print(f'\n{category.upper()}')

    for dish, price in dishes.items():
        print(f'{dish}: Ksh {price}')
served_by = input('Enter the name of the staff serving the customer: ')
receipt_number = 'WC-' + uuid.uuid4().hex[:6].upper()

# Start ordering

order_total = 0
order_list = []

while True:

    order_item = input('\nEnter your item: ')
    item_found = False

    # Search for the item
    for category, dishes in menu.items():

        for dish, price in dishes.items():

            if order_item.lower() == dish.lower():
                while True:
                    try:
                        quantity = int(input('How many would you like? '))

                        if quantity > 0:
                            break
                        else:
                            print('Quantity must be greater than zero.')
                    except ValueError:
                        print('Invalid input. Please enter a whole number.')
                item_total = price * quantity
                order_list.append({
                    'item': dish,
                    'quantity': quantity,
                    'price': price,
                    'total': item_total
                })
                order_total += item_total
                item_found = True
                print(f'{dish} * {quantity} added successfully. Item total: Ksh {item_total}')
                break

        if item_found:
            break

    # Check whether item exists
    if not item_found:
        print("We don't have that item.")
        continue

    # Ask for another item
    while True:
        order = input('Do you want anything else please? (Yes/No): ').lower()

        if order == 'yes':
            break
        elif order == 'no':
            break
        else:
            print('Invalid response. Please enter Yes or No.')
    if order == 'no':
        break

# Display final bill

print(f'served by: {served_by}')
print(f'Receipt No: {receipt_number}')

print('-' * 40)

print(f"{'ITEM':<18}{'QTY':<6}{'AMOUNT':>16}")
print('-' * 40)

for order in order_list:
    print(
        f"{order['item']:<18}"
        f"{order['quantity']:<6}"
        f"{'Ksh ' + str(order['total']):>16}"
    )
print('-' * 40)
print(f"{'GRAND TOTAL':<24}{'Ksh ' + str(order_total):>16}")
print('-' * 40)

print(' THANK YOU FOR VISITING, WELCOME AGAIN ')
print('    WESTGATE RESORT, ELDORET KENYA     ')
print('=' * 40)

            
 