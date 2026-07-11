-- USERS
INSERT INTO users (id, name, monthly_salary, net_balance) VALUES
(1, 'Rajesh', 50000, 100000),
(2, 'Amit', 65000, 100000),
(3, 'Priya', 72000, 100000),
(4, 'Neha', 55000, 100000),
(5, 'Rahul', 80000, 100000);

-- TRANSACTIONS

INSERT INTO transactions (user_id, amount, transaction_type) VALUES
-- User 1
(1, 250, 'debit'),
(1, 1200, 'debit'),
(1, 5000, 'debit'),
(1, 35000, 'credit'),
(1, 1500, 'debit'),

-- User 2
(2, 450, 'debit'),
(2, 900, 'debit'),
(2, 1800, 'debit'),

-- User 3
(3, 1500, 'debit'),
(3, 1200, 'debit'),
(3, 800, 'debit'),
(3, 15000, 'credit'),
(3, 1750, 'debit'),
(3, 1000, 'debit'),

-- User 4
(4, 3200, 'debit'),
(4, 1200, 'debit'),

-- User 5
(5, 950, 'debit'),
(5, 1800, 'debit');
