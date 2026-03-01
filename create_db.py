import sqlite3

# Create database file
conn = sqlite3.connect("tech.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tech_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brand TEXT,
    category TEXT,
    model TEXT,
    description TEXT,
    release_year INTEGER,
    price_usd REAL,
    rating REAL
)
""")

# Insert data
products = [
     ("Apple", "Smartphone", "iPhone 15", "6.1-inch display, A16 chip, improved dual-camera system", 2023, 799, 9.6),
    ("Apple", "Smartphone", "iPhone 15 Pro", "Titanium body, A17 Pro chip, 48MP camera", 2023, 999, 9.8),
    ("Apple", "Smartphone", "iPhone 14", "6.1-inch display, A15 chip, dual-camera system", 2022, 699, 9.3),
    ("Apple", "Smartphone", "iPhone SE 3", "Compact design with A15 chip", 2022, 429, 9.0),
    ("Apple", "Laptop", "MacBook Air M2", "13-inch lightweight laptop with M2 chip", 2022, 1099, 9.5),
    ("Apple", "Laptop", "MacBook Pro 14 M2 Pro", "14-inch Pro laptop with M2 Pro chip", 2023, 1999, 9.7),
    ("Apple", "Laptop", "MacBook Pro 16 M2 Max", "High-end 16-inch laptop with M2 Max", 2023, 3499, 9.9),
    ("Apple", "Tablet", "iPad Pro 12.9", "Liquid Retina XDR display, M2 chip", 2022, 1099, 9.7),
    ("Apple", "Tablet", "iPad Air M1", "Powerful tablet with Apple M1 chip", 2022, 599, 9.4),
    ("Apple", "Tablet", "iPad 10th Gen", "Affordable iPad with A14 chip", 2022, 449, 9.0),
    ("Apple", "Smartwatch", "Apple Watch Series 9", "Advanced health tracking and S9 chip", 2023, 399, 9.3),
    ("Apple", "Earbuds", "AirPods Pro 2", "Active Noise Cancellation and spatial audio", 2022, 249, 9.4),
    ("Apple", "Desktop", "iMac 24 M3", "24-inch all-in-one desktop with M3 chip", 2023, 1299, 9.5),
    ("Apple", "Desktop", "Mac Studio M2 Ultra", "High-performance desktop for professionals", 2023, 3999, 9.8),
    ("Samsung", "Smartphone", "Galaxy S24", "6.2-inch AMOLED display, Snapdragon 8 Gen 3", 2024, 799, 9.5),
    ("Samsung", "Smartphone", "Galaxy S24 Ultra", "200MP camera, S-Pen support", 2024, 1199, 9.7),
    ("Samsung", "Smartphone", "Galaxy Z Fold5", "Foldable display smartphone", 2023, 1799, 9.4),
    ("Samsung", "Smartphone", "Galaxy A54", "Mid-range smartphone with great battery", 2023, 449, 8.7),
    ("Samsung", "Laptop", "Galaxy Book3 Pro", "Lightweight laptop with AMOLED display", 2023, 1249, 9.2),
    ("Samsung", "Laptop", "Galaxy Book2 360", "2-in-1 convertible laptop", 2022, 999, 9.0),
    ("Samsung", "Tablet", "Galaxy Tab S9", "High-end Android tablet with AMOLED display", 2023, 799, 9.3),
    ("Samsung", "Tablet", "Galaxy Tab S9 Ultra", "Large 14.6-inch premium tablet", 2023, 1199, 9.4),
    ("Samsung", "Tablet", "Galaxy Tab A8", "Affordable tablet for everyday use", 2022, 229, 8.5),
    ("Samsung", "Smartwatch", "Galaxy Watch 6", "Advanced fitness and sleep tracking", 2023, 299, 9.1),
    ("Samsung", "Earbuds", "Galaxy Buds2 Pro", "Premium wireless earbuds with ANC", 2022, 229, 9.2),
    ("Samsung", "TV", "Neo QLED 8K", "Premium 8K Smart TV with AI upscaling", 2023, 2999, 9.6),
    ("Samsung", "Monitor", "Odyssey OLED G9", "49-inch curved gaming monitor", 2023, 1799, 9.7)
]


cursor.executemany("""
INSERT INTO tech_products (brand, category, model, description, release_year, price_usd, rating)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", products)

conn.commit()
conn.close()

print("Database created successfully!")