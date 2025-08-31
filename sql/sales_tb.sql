CREATE TABLE IF NOT EXISTS sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_date DATE,
    customer_name VARCHAR(100),
    product VARCHAR(100),
    quantity INTEGER,
    price DECIMAL(10,2)
);
