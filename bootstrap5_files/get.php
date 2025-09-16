<?php
// URL FastAPI-сервера
$url = 'http://127.0.0.1:8001/status/';

// Инициализация cURL
$curl = curl_init();

// Устанавливаем опции по одной с помощью curl_setopt
curl_setopt($curl, CURLOPT_URL, $url);
curl_setopt($curl, CURLOPT_RETURNTRANSFER, true);// Вернуть ответ как строку
curl_setopt($curl, CURLOPT_CUSTOMREQUEST, 'GET');// Метод запроса — GET
// Заголовки
curl_setopt($curl, CURLOPT_HTTPHEADER, array(
    'Accept: application/json'
));
curl_setopt($curl, CURLOPT_TIMEOUT, 10);

// Выполнение запроса
$response = curl_exec($curl);
$httpCode = curl_getinfo($curl, CURLINFO_HTTP_CODE);
$error = curl_error($curl);

// Закрытие соединения
curl_close($curl);

// Проверка на сетевые ошибки
if ($error) {
    die("Ошибка подключения к API: " . $error);
}

// Проверка HTTP-статуса
if ($httpCode === 200) {
    // Успешный ответ
    $data = json_decode($response, true);
    if (json_last_error() === JSON_ERROR_NONE) {
        echo "Успешно!\n";
        echo "Статус: " . $data['status'] . "\n";
        echo "Количество данных: " . $data['data_count'] . "\n";
    } else {
        echo "Ошибка парсинга JSON: " . json_last_error_msg();
    }
} elseif ($httpCode === 404) {
    echo "Ошибка: 404. Проверьте URL или запущено ли API.";
} else {
    // Другие ошибки, например, 400
    echo "Ошибка HTTP {$httpCode}";
}