from flask import Flask, render_template, request

app = Flask(__name__)

cart = {}
orders = []

menu = {
    "Burger": "🍔",
    "Pizza": "🍕",
    "Cold Drink": "🥤",
    "Sandwich": "🥪",
    "Pasta": "🍝",
    "Noodles": "🍜",
    "Fries": "🍟",
    "Coffee": "☕",
    "Tea": "🍵",
    "Momos": "🥟",
    "Roll": "🌯",
    "Paneer Tikka": "🍢",
    "Dosa": "🥞",
    "Idli": "🍚",
    "Samosa": "🥟",
    "Chowmein": "🍜",
    "Manchurian": "🍲",
    "Ice Cream": "🍨",
    "Shake": "🥤",
    "Juice": "🧃"
}

def sort_items(arr):
    keys = list(arr.keys())
    n = len(keys)
    for i in range(n):
        for j in range(0, n-i-1):
            if keys[j] > keys[j+1]:
                keys[j], keys[j+1] = keys[j+1], keys[j]

    sorted_cart = {}
    for key in keys:
        sorted_cart[key] = arr[key]

    return sorted_cart

@app.route('/')
def home():
    return render_template("login.html", error="")

@app.route('/login_check', methods=['POST'])
def login_check():
    username = request.form['username']
    password = request.form['password']

    if password == "1234":
        return render_template("index.html", menu=menu)
    else:
        return render_template("login.html", error="Invalid Login ❌")

@app.route('/add', methods=['POST'])
def add():
    item = request.form['item']

    if item in cart:
        cart[item] += 1
    else:
        cart[item] = 1

    return render_template("index.html", menu=menu)

@app.route('/menu')
def menu_page():
    return render_template("index.html", menu=menu)

@app.route('/remove', methods=['POST'])
def remove():
    item = request.form['item']

    if item in cart:
        cart[item] -= 1
        if cart[item] <= 0:
            del cart[item]

    return render_template("cart.html", cart=cart)

@app.route('/cart')
def show_cart():
    sorted_cart = sort_items(cart)
    return render_template("cart.html", cart=sorted_cart)

@app.route('/order')
def place_order():
    for item in cart:
     for i in range(cart[item]):
        orders.append(item)

    cart.clear()

    return render_template("order.html", orders=orders)

if __name__ == '__main__':
    app.run(debug=True)