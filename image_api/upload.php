<?php
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    die("Метод не поддерживается.");
}

if (!isset($_FILES['image']) || $_FILES['image']['error'] !== UPLOAD_ERR_OK) {
    die("Ошибка загрузки файла.");
}

$filePath = $_FILES['image']['tmp_name'];
$fileName = $_FILES['image']['name'];

// Проверка, что это действительно изображение
if (!getimagesize($filePath)) {
    die("Файл не является изображением.");
}

// URL вашего FastAPI-сервера
$apiUrl = 'http://127.0.0.1:8001/upload-image/';

// Инициализация cURL для отправки файла в FastAPI
$curl = curl_init();

curl_setopt($curl, CURLOPT_URL, $apiUrl);
curl_setopt($curl, CURLOPT_POST, true);

// Подготовка файла для multipart/form-data
$cFile = new CURLFile($filePath, $_FILES['image']['type'], $fileName);

$postData = [
    'file' => $cFile
];

curl_setopt($curl, CURLOPT_POSTFIELDS, $postData);
curl_setopt($curl, CURLOPT_RETURNTRANSFER, true);
curl_setopt($curl, CURLOPT_HTTPHEADER, [
    // Заголовки не обязательны при multipart, но можно добавить
]);
curl_setopt($curl, CURLOPT_TIMEOUT, 30);

// Выполнение запроса к FastAPI
$response = curl_exec($curl);
$httpCode = curl_getinfo($curl, CURLINFO_HTTP_CODE);
$error = curl_error($curl);

curl_close($curl);

// Обработка ошибок cURL
if ($error) {
    die("Ошибка соединения с API: " . htmlspecialchars($error));
}

// Парсим ответ от FastAPI
$result = json_decode($response, true);

if (json_last_error() !== JSON_ERROR_NONE) {
    die("Ошибка парсинга ответа от API: " . htmlspecialchars($response));
}

// Вывод результата пользователю
if ($httpCode === 200 && isset($result['status']) && $result['status'] === 'success') {
    echo "<h3>Успешно! Изображение обработано</h3>";
    echo "<p><strong>Имя файла:</strong> {$result['filename']}</p>";
    echo "<p><strong>Тип:</strong> {$result['content_type']}</p>";
    echo "<p><strong>Размер массива:</strong> {$result['shape'][0]} × {$result['shape'][1]} × {$result['shape'][2]}</p>";
} else {
    $errorMessage = $result['detail'] ?? 'Неизвестная ошибка';
    echo "<h3>Ошибка при обработке изображения</h3>";
    echo "<p><strong>Сообщение:</strong> " . htmlspecialchars($errorMessage) . "</p>";
}
?>