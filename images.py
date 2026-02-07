def add_criminal(name, image_path):
    conn =connect_db()
    cursor = conn.cursor()

    # Open image in binary mode
    with open(image_path, 'rb') as file:
        binary_data = file.read()

    # Insert into table
    sql = "INSERT INTO image (name, image) VALUES (John,"E:\Downloads\criminal.jpg")"
    cursor.execute(sql, (name, binary_data))
    conn.commit()

    cursor.close()
    conn.close()
    print(f"{name} added successfully!")
