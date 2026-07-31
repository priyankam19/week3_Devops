from flask import Flask, render_template, request, redirect, url_url_for

app = Flask(__name__)

@app.route('/')
def home():
    return redirect(url_for('register'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Retrieve form data
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Process data (e.g., save to a database)
        print(f"New User: {name}, Email: {email}")
        
        return "Registration Successful!"
        
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
