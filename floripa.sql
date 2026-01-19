-- 1. Create the Database
CREATE DATABASE proyecto_floripa;

-- 2. Create the Table for Reviews
CREATE TABLE floripa_reviews (
    id SERIAL PRIMARY KEY,
    review_text TEXT,
    sentiment_label VARCHAR(20), 
    category VARCHAR(50),
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Utility Query for Verification (Run this to check the distribution of the 10 reviews)
SELECT category, COUNT(*) as total_menciones
FROM floripa_reviews
GROUP BY category
ORDER BY total_menciones DESC;