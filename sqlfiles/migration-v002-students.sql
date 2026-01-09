CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100),
    promo VARCHAR(50)
);

INSERT INTO students (nom, promo) VALUES
    ('Alice Dupont', 'M2 2024'),
    ('Bob Martin', 'M2 2024'),
    ('Charlie Bernard', 'M2 2024'),
    ('Diana Petit', 'M2 2024'),
    ('Eve Moreau', 'M2 2024');
