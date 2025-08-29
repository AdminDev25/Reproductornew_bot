-- MySQL migrations fayli
-- Loyihada kerakli jadvallar va strukturalar yaratish

-- Admin ro'yxatdan o'tgan ma'lumotlar jadvali
CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    telegram_login VARCHAR(255) NOT NULL,
    telegram_username VARCHAR(255) NOT NULL,
    telegram_id BIGINT NOT NULL UNIQUE,
    bookmaker_site VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    accounting_login VARCHAR(255) NOT NULL,
    accounting_password VARCHAR(255) NOT NULL,
    account_id VARCHAR(255) NOT NULL,
    account_url VARCHAR(500) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- O'yin statistikasi jadvali
CREATE TABLE IF NOT EXISTS game_stats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    game_type VARCHAR(50) NOT NULL,  -- 'aviator' yoki 'luckyjet'
    round_number INT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME,
    coefficient FLOAT,
    bets_count INT,
    result FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Session va vaqtinchalik ma'lumotlar
CREATE TABLE IF NOT EXISTS sessions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    admin_id BIGINT NOT NULL,
    session_data JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Loglar jadvali
CREATE TABLE IF NOT EXISTS logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    log_type VARCHAR(50),
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
