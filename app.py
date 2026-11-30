from flask import Flask

@app.route('/')
def home():
    return "Welcome to cafe app!"

@app.route('/login')
def login():
    return "Login successful!"

@app.route('/order')
def order():
    return "Orders"

@app.route('/alerts')
def alerts():
    return "Notifications"

if __name__ == '__main__':
    app.run(debug=True)

