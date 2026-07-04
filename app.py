from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""

    if request.method == "POST":
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                result = "Cannot divide by zero"
            else:
                result = num1 / num2

    return f"""
    <html>
    <head><title>Simple Calculator</title></head>
    <body style="font-family:Arial;text-align:center;margin-top:50px;">
        <h2>Simple Calculator</h2>
        <form method="POST">
            <input type="number" name="num1" step="any" required><br><br>
            <input type="number" name="num2" step="any" required><br><br>

            <select name="operation">
                <option value="+">Addition</option>
                <option value="-">Subtraction</option>
                <option value="*">Multiplication</option>
                <option value="/">Division</option>
            </select><br><br>

            <button type="submit">Calculate</button>
        </form>

        <h3>Result: {result}</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)