# import necessary libraries
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello World, welcome to my home page'

@app.route('/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'Beyster')
    return f'Hello {name}'

@app.route('/add', methods=['POST'])
def calculate_discount():
    data = request.json
    
    # base price of item
    price = data.get('price', 0)
    # discount percentage
    discount = data.get('discount', 0)
    
    # Apply discount
    final_price = price - (price * discount / 100)
    
    return jsonify({
        'original_price': price,
        'discount_percent': discount,
        'final_price': round(final_price, 2)
    })

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)