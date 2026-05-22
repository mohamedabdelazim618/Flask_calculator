from flask import Flask, render_template, url_for, request
from calc import add, subtract, multiply, divide
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World!"

@app.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    error = None
    
    if request.method == 'POST':
        try:
            num1 = float(request.form.get('num1'))
            num2 = float(request.form.get('num2'))
            operation = request.form.get('operation')
            
            if operation == 'add':
                result = add(num1, num2)
            elif operation == 'subtract':
                result = subtract(num1, num2)
            elif operation == 'multiply':
                result = multiply(num1, num2)
            elif operation == 'divide':
                result = divide(num1, num2)
        except ValueError as e:
            error = str(e)
        except Exception as e:
            error = "Invalid input. Please enter numbers."
    
    return render_template('calculator.html', result=result, error=error)

@app.route('/about')
def about():
    return render_template('about.html')















if __name__ == '__main__':
    app.run(debug=True)