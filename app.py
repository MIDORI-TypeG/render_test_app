from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = None
    error = None
    if request.method == 'POST':
        try:
            num1 = float(request.form['number1'])
            num2 = float(request.form['number2'])
            operator = request.form['operator']

            if operator == 'add':
                result = num1 + num2
            elif operator == 'subtract':
                result = num1 - num2
            elif operator == 'multiply':
                result = num1 * num2
            elif operator == 'divide':
                if num2 == 0:
                    error = "Error: Cannot divide by zero!"
                else:
                    result = num1 / num2
        except ValueError:
            error = "Error: Invalid input. Please enter numbers only."
        except Exception as e:
            error = f"An unexpected error occurred: {e}"

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
