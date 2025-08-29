<?php
error_reporting(E_ALL);
ini_set('display_errors', 1);

require_once __DIR__ . '/config.py';  // Agar Python orqali DB sozlangan bo‘lsa, mos fayl
require_once __DIR__ . '/database/db.php';

$files = [
    "config.py",
    "database/db.py",
    "database/migrations.sql",
    "main.py",
    "requirements.txt",
    "package.json",
    "scraper.js",
    "parser.py",
    "handlers.py",
    "utils.py",
    "production_engine.py",
    "modules/register.py",
    "modules/cabinet.py",
    "modules/games.py",
    "modules/notifier.py",
    "web/aviator.html",
    "web/luckyjet.html",
    "aviator.js",
    "luckyjet.js",
    "sessions/session.json"
];

echo "<html><head><meta charset='UTF-8'><title>Reproductornew Bot Tester</title>
<style>
body { font-family: Arial, sans-serif; background:#f9f9f9; }
table { border-collapse: collapse; width: 100%; background:white; }
th, td { border: 1px solid #ccc; padding: 8px; }
th { background: #eee; }
.ok { background: #d4edda; }
.err { background: #f8d7da; }
</style></head><body>";

echo "<h2>Reproductornew_bot Loyihasi Test Natijalari</h2>";
echo "<table>
<tr><th>Fayl</th><th>Holati</th><th>Xabar</th></tr>";

foreach ($files as $file) {
    $path = __DIR__ . '/' . $file;

    if (!file_exists($path)) {
        echo "<tr class='err'><td>$file</td><td>❌ Mavjud emas</td><td>Fayl topilmadi</td></tr>";
        continue;
    }

    // PHP va Python fayllarni sintaksis tekshirish
    if (preg_match('/\.php$/', $file)) {
        $output = null;
        $return_var = null;
        exec("php -l " . escapeshellarg($path), $output, $return_var);

        if ($return_var !== 0) {
            echo "<tr class='err'><td>$file</td><td>❌ Xato</td><td>" . htmlspecialchars(implode("\n", $output)) . "</td></tr>";
            continue;
        }
    }

    if (preg_match('/\.py$/', $file)) {
        $output = null;
        $return_var = null;
        exec("python -m py_compile " . escapeshellarg($path), $output, $return_var);
        if ($return_var !== 0) {
            echo "<tr class='err'><td>$file</td><td>❌ Xato</td><td>" . htmlspecialchars(implode("\n", $output)) . "</td></tr>";
            continue;
        }
    }

    // SQL fayllarini faqat mavjudligini tekshirish
    if (preg_match('/\.sql$/', $file)) {
        echo "<tr class='ok'><td>$file</td><td>✅ OK</td><td>SQL fayl mavjud</td></tr>";
        continue;
    }

    // JS va HTML fayllarni faqat mavjudligini tekshirish
    if (preg_match('/\.(js|html)$/', $file)) {
        echo "<tr class='ok'><td>$file</td><td>✅ OK</td><td>Fayl mavjud</td></tr>";
        continue;
    }

    echo "<tr class='ok'><td>$file</td><td>✅ OK</td><td>Xatolik topilmadi</td></tr>";
}

// ✅ MySQL ulanishini tekshirish
echo "<tr><th colspan='3'>DB ulanish testi</th></tr>";
try {
    $pdo = cfg_db_pdo();  // db.php ichidagi PDO ulanish funksiyasi
    $stmt = $pdo->query("SELECT 1");
    if ($stmt) {
        echo "<tr class='ok'><td colspan='3'>✅ DB ulanish muvaffaqiyatli!</td></tr>";
    } else {
        echo "<tr class='err'><td colspan='3'>❌ DB ulanish amalga oshmadi!</td></tr>";
    }
} catch (PDOException $e) {
    echo "<tr class='err'><td colspan='3'>❌ DB ulanish xatosi: " . htmlspecialchars($e->getMessage(), ENT_QUOTES, 'UTF-8') . "</td></tr>";
}

echo "</table></body></html>";
