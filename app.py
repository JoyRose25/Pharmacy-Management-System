from flask import Flask, render_template, request, redirect, url_for
import oracledb

# Initialize Oracle client
oracledb.init_oracle_client()

app = Flask(__name__)

# ==========================================
# DATABASE CONNECTION
# ==========================================
def get_db_connection():
    conn = oracledb.connect(
        user="SYSTEM",
        password="2460481",
        dsn="localhost:1521/xe"
    )
    return conn

# ==========================================
# PAGE VIEWING ROUTES
# ==========================================
@app.route('/')
def home():
    return render_template('index.html')




@app.route('/test_db')
def test_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT SYSDATE FROM dual")
        result = cursor.fetchone()
        cursor.close(); conn.close()
        return f"✅ Database connected! Current Oracle time: {result[0]}"
    except Exception as e:
        return f"❌ Database connection failed: {e}"



    




@app.route('/customer')
def customer():
    return render_template('customer.html')

@app.route('/update_customer_page')
def update_customer_page():
    return render_template('update_customer.html')

@app.route('/delete_customer_page')
def delete_customer_page():
    return render_template('delete_customer.html')

@app.route('/display_customer')
def display_customer():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM CUSTOMER")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_customer.html', customer_data=data)

@app.route('/add_customer', methods=['POST'])
def add_customer():
    cust_id = request.form['cust_id']
    name = request.form['name']
    phone = request.form['phone_number']
    gender = request.form['gender']
    email = request.form['email']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO CUSTOMER (CUST_ID, NAME, PHONE_NUMBER, GENDER, EMAIL)
        VALUES (:1, :2, :3, :4, :5)
    """, (cust_id, name, phone, gender, email))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_customer'))

@app.route('/update_customer', methods=['POST'])
def update_customer():
    # Convert numeric fields properly
    cust_id = int(request.form['cust_id'])  # must be integer
    name = request.form['name'] or None
    phone = request.form['phone_number']
    phone = int(phone) if phone else None   # convert only if not empty
    gender = request.form['gender'] or None
    email = request.form['email'] or None

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE CUSTOMER
        SET NAME=:name, PHONE_NUMBER=:phone, GENDER=:gender, EMAIL=:email
        WHERE CUST_ID=:cust_id
    """, {
        "cust_id": cust_id,
        "name": name,
        "phone": phone,
        "gender": gender,
        "email": email
    })
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_customer'))


@app.route('/delete_customer', methods=['POST'])
def delete_customer():
    cust_id = request.form['cust_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM CUSTOMER WHERE CUST_ID=:1", (cust_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_customer'))



# PAGE ROUTES
@app.route('/medicine')
def medicine():
    return render_template('medicine.html')

@app.route('/update_medicine_page')
def update_medicine_page():
    return render_template('update_medicine.html')

@app.route('/delete_medicine_page')
def delete_medicine_page():
    return render_template('delete_medicine.html')

@app.route('/display_medicine')
def display_medicine():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM MEDICINE")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_medicine.html', medicine_data=data)

# LOGIC ROUTES
@app.route('/add_medicine', methods=['POST'])
def add_medicine():
    med_id = request.form['med_id']
    name = request.form['name']
    brand = request.form['brand']
    price = request.form['price']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO MEDICINE (MED_ID, NAME, BRAND, PRICE)
        VALUES (:1, :2, :3, :4)
    """, (med_id, name, brand, price))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_medicine'))

@app.route('/update_medicine', methods=['POST'])
def update_medicine():
    # Convert numeric fields properly
    med_id = int(request.form['med_id'])  # must be integer
    name = request.form.get('name') or None
    brand = request.form.get('brand') or None
    price = request.form.get('price')
    price = float(price) if price else None  # convert only if not empty

    conn = get_db_connection()
    cursor = conn.cursor()

    # Update only provided fields
    if name:
        cursor.execute("UPDATE MEDICINE SET NAME=:name WHERE MED_ID=:med_id",
                       {"name": name, "med_id": med_id})
    if brand:
        cursor.execute("UPDATE MEDICINE SET BRAND=:brand WHERE MED_ID=:med_id",
                       {"brand": brand, "med_id": med_id})
    if price is not None:
        cursor.execute("UPDATE MEDICINE SET PRICE=:price WHERE MED_ID=:med_id",
                       {"price": price, "med_id": med_id})

    conn.commit()
    cursor.close(); conn.close()

    return redirect(url_for('display_medicine'))




@app.route('/delete_medicine', methods=['POST'])
def delete_medicine():
    med_id = request.form['med_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM MEDICINE WHERE MED_ID=:1", (med_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_medicine'))





# PAGE ROUTES
@app.route('/supplier')
def supplier():
    return render_template('supplier.html')

@app.route('/update_supplier_page')
def update_supplier_page():
    return render_template('update_supplier.html')

@app.route('/delete_supplier_page')
def delete_supplier_page():
    return render_template('delete_supplier.html')

@app.route('/display_supplier')
def display_supplier():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM SUPPLIER")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_supplier.html', supplier_data=data)

# LOGIC ROUTES
@app.route('/add_supplier', methods=['POST'])
def add_supplier():
    supp_id = request.form['supp_id']
    name = request.form['name']
    phone = request.form['phone_number']
    license_no = request.form['license_number']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO SUPPLIER (SUPP_ID, NAME, PHONE_NUMBER, LICENSE_NUMBER)
        VALUES (:1, :2, :3, :4)
    """, (supp_id, name, phone, license_no))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_supplier'))
@app.route('/update_supplier', methods=['POST'])
def update_supplier():
    # Convert numeric fields properly
    supp_id = int(request.form['supp_id'])  # must be integer
    name = request.form.get('name') or None
    phone = request.form.get('phone_number')
    phone = int(phone) if phone else None

    license_no = request.form.get('license_number')
    license_no = int(license_no) if license_no else None

    conn = get_db_connection()
    cursor = conn.cursor()

    # Update only provided fields
    if name:
        cursor.execute("UPDATE SUPPLIER SET NAME=:name WHERE SUPP_ID=:supp_id",
                       {"name": name, "supp_id": supp_id})
    if phone is not None:
        cursor.execute("UPDATE SUPPLIER SET PHONE_NUMBER=:phone WHERE SUPP_ID=:supp_id",
                       {"phone": phone, "supp_id": supp_id})
    if license_no is not None:
        cursor.execute("UPDATE SUPPLIER SET LICENSE_NUMBER=:license_no WHERE SUPP_ID=:supp_id",
                       {"license_no": license_no, "supp_id": supp_id})

    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_supplier'))

@app.route('/delete_supplier', methods=['POST'])
def delete_supplier():
    supp_id = request.form['supp_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM SUPPLIER WHERE SUPP_ID=:1", (supp_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_supplier'))








# PAGE ROUTES
@app.route('/prescription')
def prescription():
    return render_template('prescription.html')

@app.route('/update_prescription_page')
def update_prescription_page():
    return render_template('update_prescription.html')

@app.route('/delete_prescription_page')
def delete_prescription_page():
    return render_template('delete_prescription.html')

@app.route('/display_prescription')
def display_prescription():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PRESCRIPTION")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_prescription.html', prescription_data=data)

# LOGIC ROUTES
@app.route('/add_prescription', methods=['POST'])
def add_prescription():
    pres_id = request.form['pres_id']
    cust_id = request.form['cust_id']
    doctor_name = request.form['doctor_name']
    pres_date = request.form['pres_date']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO PRESCRIPTION (PRES_ID, CUST_ID, DOCTOR_NAME, PRES_DATE)
        VALUES (:1, :2, :3, TO_DATE(:4, 'YYYY-MM-DD'))
    """, (pres_id, cust_id, doctor_name, pres_date))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_prescription'))

@app.route('/update_prescription', methods=['POST'])
def update_prescription():
    # Convert numeric fields properly
    pres_id = int(request.form['pres_id'])  # must be integer
    cust_id = request.form.get('cust_id')
    cust_id = int(cust_id) if cust_id else None

    doctor_name = request.form.get('doctor_name') or None
    pres_date = request.form.get('pres_date') or None  # format: YYYY-MM-DD

    conn = get_db_connection()
    cursor = conn.cursor()

    # Update only provided fields
    if cust_id is not None:
        cursor.execute("UPDATE PRESCRIPTION SET CUST_ID=:cust_id WHERE PRES_ID=:pres_id",
                       {"cust_id": cust_id, "pres_id": pres_id})
    if doctor_name:
        cursor.execute("UPDATE PRESCRIPTION SET DOCTOR_NAME=:doctor_name WHERE PRES_ID=:pres_id",
                       {"doctor_name": doctor_name, "pres_id": pres_id})
    if pres_date:
        cursor.execute("UPDATE PRESCRIPTION SET PRES_DATE=TO_DATE(:pres_date, 'YYYY-MM-DD') WHERE PRES_ID=:pres_id",
                       {"pres_date": pres_date, "pres_id": pres_id})

    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_prescription'))


@app.route('/delete_prescription', methods=['POST'])
def delete_prescription():
    pres_id = request.form['pres_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM PRESCRIPTION WHERE PRES_ID=:1", (pres_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_prescription'))





# PAGE ROUTES
@app.route('/stock')
def stock():
    return render_template('stock.html')

@app.route('/update_stock_page')
def update_stock_page():
    return render_template('update_stock.html')

@app.route('/delete_stock_page')
def delete_stock_page():
    return render_template('delete_stock.html')

@app.route('/display_stock')
def display_stock():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM STOCK")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_stock.html', stock_data=data)

# LOGIC ROUTES
@app.route('/add_stock', methods=['POST'])
def add_stock():
    med_id = request.form['med_id']
    quantity = request.form['quantity']
    reorder_level = request.form['reorder_level']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO STOCK (MED_ID, QUANTITY, REORDER_LEVEL)
        VALUES (:1, :2, :3)
    """, (med_id, quantity, reorder_level))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_stock'))

@app.route('/update_stock', methods=['POST'])
def update_stock():
    # Convert numeric fields properly
    med_id = int(request.form['med_id'])  # must be integer
    quantity = request.form.get('quantity')
    quantity = int(quantity) if quantity else None

    reorder_level = request.form.get('reorder_level')
    reorder_level = int(reorder_level) if reorder_level else None

    conn = get_db_connection()
    cursor = conn.cursor()

    # Update only provided fields
    if quantity is not None:
        cursor.execute("UPDATE STOCK SET QUANTITY=:quantity WHERE MED_ID=:med_id",
                       {"quantity": quantity, "med_id": med_id})
    if reorder_level is not None:
        cursor.execute("UPDATE STOCK SET REORDER_LEVEL=:reorder_level WHERE MED_ID=:med_id",
                       {"reorder_level": reorder_level, "med_id": med_id})

    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_stock'))

@app.route('/delete_stock', methods=['POST'])
def delete_stock():
    med_id = request.form['med_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM STOCK WHERE MED_ID=:1", (med_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_stock'))






# PAGE ROUTES
@app.route('/employee')
def employee():
    return render_template('employee.html')

@app.route('/update_employee_page')
def update_employee_page():
    return render_template('update_employee.html')

@app.route('/delete_employee_page')
def delete_employee_page():
    return render_template('delete_employee.html')

@app.route('/display_employee')
def display_employee():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM EMPLOYEE")
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return render_template('display_employee.html', employee_data=data)

# LOGIC ROUTES
@app.route('/add_employee', methods=['POST'])
def add_employee():
    emp_id = request.form['emp_id']
    name = request.form['name']
    phone = request.form['phone_number']
    salary = request.form['salary']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO EMPLOYEE (EMP_ID, NAME, PHONE_NUMBER, SALARY)
        VALUES (:1, :2, :3, :4)
    """, (emp_id, name, phone, salary))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_employee'))

@app.route('/update_employee', methods=['POST'])
def update_employee():
    # Convert numeric fields properly
    emp_id = int(request.form['emp_id'])  # must be integer
    name = request.form.get('name') or None
    phone = request.form.get('phone_number')
    phone = int(phone) if phone else None   # convert only if not empty
    salary = request.form.get('salary')
    salary = float(salary) if salary else None  # salary allows decimals

    conn = get_db_connection()
    cursor = conn.cursor()

    # Update only provided fields
    if name:
        cursor.execute("UPDATE EMPLOYEE SET NAME=:name WHERE EMP_ID=:emp_id",
                       {"name": name, "emp_id": emp_id})
    if phone is not None:
        cursor.execute("UPDATE EMPLOYEE SET PHONE_NUMBER=:phone WHERE EMP_ID=:emp_id",
                       {"phone": phone, "emp_id": emp_id})
    if salary is not None:
        cursor.execute("UPDATE EMPLOYEE SET SALARY=:salary WHERE EMP_ID=:emp_id",
                       {"salary": salary, "emp_id": emp_id})

    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_employee'))


@app.route('/delete_employee', methods=['POST'])
def delete_employee():
    emp_id = request.form['emp_id']
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM EMPLOYEE WHERE EMP_ID=:1", (emp_id,))
    conn.commit()
    cursor.close(); conn.close()
    return redirect(url_for('display_employee'))






# ==========================================
# START THE SERVER
# ==========================================
if __name__ == '__main__':
    app.run(debug=True)
