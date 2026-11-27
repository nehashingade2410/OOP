"""
Assignment:
1. Login System- Wrong Password
2. Movie Ticket booking- Seat allocation
3. Online shopping- Product out of stock
4. Mobile Recharge- min Rs. 10
5. ATM - Daily withdrawal limit

****************************************

# Login System - Wrong Password

user_id = ('nehashingade2410')
user_password = 'neha2410'

try:
    user = input('Enter username: ')
    password = input('Enter password: ')

    if user == user_id  and password == user_password:
        print('Login Successful !!')
    elif user != user_id:
        print('Error: Invalid username')
    else:
        raise ValueError('Wrong password')

except ValueError as e:
    print(e)

*****************************************

#  Movie Ticket booking- Seat allocation

available_seats = [1,2,3,4,5]
booked_seats = []

try:
    print('Welcome to Movie Ticket Booking !')
    print('Available seats: ', available_seats)

    seat = int(input('Enter the seat number: '))

    if seat < 1 or seat > 5:
        raise ValueError('Invalid seat number')

    if seat in booked_seats:
        raise Exception('Seat is already booked!')

    booked_seats.append(seat)
    available_seats.remove(seat)

    print('Seat booked successfully!')
    print('Booked seats: ', booked_seats)
    print('Available seats: ',available_seats)

except ValueError as e:
    print(e)
except Exception as e:
    print(e)

=========================================

# Online shopping- Product out of stock

products = {
    "Laptop": {"price": 50000, "stock": 2},
    "Mobile": {"price": 15000, "stock": 5},
    "Headphones": {"price": 2000, "stock": 0}
}

try:
    print('Welcome to Online Shopping!')
    print("\nAvailable Products: ")

    for name,details in products.items():
        print(name,'-','stock: ', details['stock'], '-',' Price: Rs. ',details['price'])

    product_name = input('Enter product name: ').title()
    quantity = int(input('Enter quantity: '))

    if product_name not in products:
        raise ValueError('Product not found')

    if quantity <=0:
        raise ValueError('Quantity must be greater than zero')

    product = products[product_name]

    if product['stock']==0:
        raise Exception('Product is out of stock')
    if quantity > product['stock']:
        raise Exception('Insufficient stock')

    product["stock"] -= quantity
    total = product["price"] * quantity

    print("\nOrder placed successfully!")
    print("Product:", product_name)
    print("Quantity:", quantity)
    print("Total Price: Rs.", total)
    print("Remaining Stock:", product["stock"])

except ValueError as e:
    print("Input Error:", e)

======================================

# Mobile Recharge- min Rs. 10

try:
    amount = int(input("Enter recharge amount: Rs. "))

    if amount < 10:
        raise ValueError("Minimum recharge amount is Rs. 10!")

    print("Recharge successful!")
    print("Recharge Amount: Rs.", amount)

except ValueError as e:
    print("Recharge Error:", e)

==================================

# ATM - Daily withdrawal limit

balance = 50000
daily_limit = 20000
withdrawn = 0

try:
    amount = int(input("Enter withdrawal amount: Rs. "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero!")

    
    if amount > balance:
        raise Exception("Insufficient account balance!")

    if withdrawn + amount > daily_limit:
            raise Exception("Daily withdrawal limit exceeded!")
    
    balance -= amount
    withdrawn += amount

    print("Withdrawal successful!")
    print("Withdrawn amount: Rs.", amount)
    print("Remaining balance: Rs.", balance)
    print("Daily limit remaining: Rs.", daily_limit - withdrawn)

except ValueError as e:
    print("Input Error:", e)

=========================================

"""