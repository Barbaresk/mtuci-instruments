from flask import Flask, request, jsonify
from validator import EmailValidator

app = Flask(__name__)
validator = EmailValidator()


@app.route('/validate', methods=['POST'])
def validate_endpoint():
    data = request.get_json()
    if not data or 'email' not in data:
        return jsonify({"error": "Missing email"}), 400

    email = data.get('email')
    return jsonify({
        "email": email,
        "is_valid": validator.validate(email)
    })


if __name__ == '__main__':
    app.run(debug=True)