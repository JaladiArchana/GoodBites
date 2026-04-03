from flask import Flask, render_template, request, redirect
import mysql.connector
import os


app = Flask(__name__)

# MySQL Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="goodbites"
)

UPLOAD_FOLDER = os.path.join('static', 'images')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Home route - Registration page
@app.route('/')
def home():
    return render_template('register.html')

# Handle registration form submission
@app.route('/register', methods=['POST'])
def register():
    org_type = request.form['organizationType']
    org_name = request.form['organizationName']
    username = request.form['username']
    password = request.form['password']
    confirm_password = request.form['confirmPassword']

    if password != confirm_password:
        return "Passwords do not match!"

    try:
        cursor = mydb.cursor()

        # Insert into general register table
        cursor.execute(
            "INSERT INTO register (organization_type, organization_name, username, password, confirm_password) VALUES (%s, %s, %s, %s, %s)",
            (org_type, org_name, username, password, confirm_password)
        )

        # Insert into specific login table
        if org_type == 'restaurant':
            cursor.execute(
                "INSERT INTO rest_login (restaurant_name, username, password) VALUES (%s, %s, %s)",
                (org_name, username, password)
            )
        elif org_type == 'oldage':
            cursor.execute(
                "INSERT INTO oldage_login (organization_name, username, password) VALUES (%s, %s, %s)",
                (org_name, username, password)
            )

        mydb.commit()
        cursor.close()
    except Exception as e:
        return f"Error during registration: {e}"

    return redirect('/login')

# Login chooser page
@app.route('/login')
def login_page():
    return render_template('login.html')

# Restaurant Login
@app.route('/rest_login', methods=['GET', 'POST'])
def rest_login():
    if request.method == 'POST':
        restaurant_name = request.form['name']
        username = request.form['username']
        password = request.form['password']

        cursor = mydb.cursor()
        cursor.execute(
            "SELECT * FROM rest_login WHERE restaurant_name = %s AND username = %s AND password = %s",
            (restaurant_name, username, password)
        )
        result = cursor.fetchone()
        cursor.close()

        if result:
            return redirect('/rest_home')
        else:
            return "Invalid credentials! Please try again."

    return render_template('rest_login.html')

# Oldage/Orphanage Login
@app.route('/oldage_login', methods=['GET', 'POST'])
def oldage_login():
    if request.method == 'POST':
        organization_name = request.form['organization_name']
        username = request.form['username']
        password = request.form['password']

        cursor = mydb.cursor()
        cursor.execute(
            "SELECT * FROM oldage_login WHERE organization_name = %s AND username = %s AND password = %s",
            (organization_name, username, password)
        )
        result = cursor.fetchone()
        cursor.close()

        if result:
            return "Invalid credentials! Please try again."
        else:
            return redirect('/orph_home')

    return render_template('oldage_login.html')

# Restaurant home page
@app.route('/rest_home')
def rest_home():
    return render_template('rest_home.html')

# Oldage/Orphanage home page
@app.route('/orph_home')
def orph_home():
    return render_template('orph_home.html')

@app.route('/postfood', methods=['GET', 'POST'])
def postfood():
    if request.method == 'POST':
        restaurant_name = request.form['restaurant_name']
        food_type = request.form['food_type']
        food_name = request.form['food_name']
        food_quantity = request.form['food_quantity']
        description = request.form['description']
        expire_date = request.form['expire_date']
        expire_time = request.form['expire_time']
        price = request.form['price']
        food_image = request.files['food_image']

        if food_image:
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], food_image.filename)
            food_image.save(image_path)

            try:
                cursor = mydb.cursor()
                cursor.execute("""
                    INSERT INTO post_food 
                    (restaurant_name, food_type, food_name, food_quantity, description, expire_date, expire_time, price, food_image) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    restaurant_name, food_type, food_name, food_quantity,
                    description, expire_date, expire_time, price, food_image.filename
                ))
                mydb.commit()
                cursor.close()
            except Exception as e:
                return f"Error posting food: {e}"

            return redirect('/view_food')

    return render_template('postfood.html')
@app.route('/view_food')
def view_food():
    cursor = mydb.cursor()
    cursor.execute("""
        DELETE FROM post_food 
        WHERE CONCAT(expire_date, ' ', expire_time) < NOW()
    """)
    mydb.commit()

    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM post_food ORDER BY id DESC")
    food_items = cursor.fetchall()
    cursor.close()
    return render_template('view_food.html', food_items=food_items)


@app.route('/available_food')
def available_food():
    cursor = mydb.cursor()
    cursor.execute("""
        DELETE FROM post_food 
        WHERE CONCAT(expire_date, ' ', expire_time) < NOW()
    """)
    mydb.commit()

    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM post_food ORDER BY id DESC")
    food_items = cursor.fetchall()
    cursor.close()
    return render_template('available_food.html', food_items=food_items)


@app.route('/customer_donate', methods=['GET', 'POST'])
def customer_donate():
    if request.method == 'POST':
        restaurant_name = request.form.get('restaurant_name')
        donator_name = request.form.get('donator_name')
        phno = request.form.get('phno')
        email = request.form.get('email')
        food_type = request.form.get('food_type')
        food_name = request.form.get('food_name')
        food_quantity = request.form.get('food_quantity')
        description = request.form.get('description')
        expire_date = request.form.get('expire_date')
        expire_time = request.form.get('expire_time')
        food_image = request.files['food_image']

        if food_image and food_image.filename != '':
            image_path = os.path.join(app.config['UPLOAD_FOLDER'], food_image.filename)
            food_image.save(image_path)

            try:
                cursor = mydb.cursor()
                cursor.execute("""
                    INSERT INTO customer_donate 
                    (restaurant_name, donator_name, phno, email, food_type, food_name, food_quantity, description, expire_date, expire_time, food_image) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, (
                    restaurant_name, donator_name, phno, email, food_type,
                    food_name, food_quantity, description, expire_date,
                    expire_time, food_image.filename
                ))
                mydb.commit()
                cursor.close()
            except Exception as e:
                print(f"Error inserting into database: {e}")

    return render_template('customer_donate.html')
@app.route('/order_food/<int:food_id>')
def order_food(food_id):
    try:
        cursor = mydb.cursor(dictionary=True)
        cursor.execute("SELECT * FROM post_food WHERE id = %s", (food_id,))
        food = cursor.fetchone()
        cursor.close()

        if food:
            cursor = mydb.cursor()
            cursor.execute("""
                INSERT INTO orders (food_name, food_type, food_quantity, description, expire_date, expire_time, price, food_image)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                food['food_name'], food['food_type'], food['food_quantity'],
                food['description'], food['expire_date'], food['expire_time'],
                food['price'], food['food_image']
            ))
            mydb.commit()
            cursor.close()
            return redirect('/view_bookings')
        else:
            return "Food item not found!"

    except Exception as e:
        return f"Error placing order: {e}"
@app.route('/view_bookings')
def view_bookings():
    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM orders ORDER BY order_date DESC")
    bookings = cursor.fetchall()
    cursor.close()
    return render_template('view_bookings.html', bookings=bookings)


@app.route('/view_orders')
def view_orders():
    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM orders ORDER BY order_date DESC")
    orders = cursor.fetchall()
    cursor.close()
    return render_template('view_orders.html', orders=orders)

@app.route('/cancel_order/<int:order_id>', methods=['POST'])
def cancel_order(order_id):
    try:
        cursor = mydb.cursor()
        cursor.execute("DELETE FROM orders WHERE id = %s", (order_id,))
        mydb.commit()
        cursor.close()
        return redirect('/view_bookings')
    except Exception as e:
        return f"Error cancelling order: {e}"


# Run the app
if __name__ == '__main__':
    app.run(debug=True)
