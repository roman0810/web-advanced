<!DOCTYPE html>
<html lang="en">
<?php
// Получаем данные из поля формы
$userInput = $_POST['F_index'];



// URL API-сервера
$url = "http://127.0.0.1:8001/process/";

// Данные для отправки
$data = [
    'item' => $userInput
];

// Преобразуем данные в JSON
$jsonData = json_encode($data);

// Инициализация cURL
$ch = curl_init();

// Настройка cURL
curl_setopt($ch, CURLOPT_URL, $url);
curl_setopt($ch, CURLOPT_POST, true);
curl_setopt($ch, CURLOPT_POSTFIELDS, $jsonData);
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HTTPHEADER, [
    'Content-Type: application/json',
    'Accept: application/json',
]);
curl_setopt($ch, CURLOPT_TIMEOUT, 10);

// Выполнение запроса
$response = curl_exec($ch);

// Проверка на ошибки cURL
if (curl_error($ch)) {
    die("Ошибка cURL: " . curl_error($ch));
}

// Получаем HTTP-статус
$httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);

// Закрываем cURL
curl_close($ch);

// Обработка ответа
if ($httpCode === 200) {
    $result = json_decode($response, true);
    $Fibonachi = $result['result'];
} else {
    $Fibonachi = "Ошибка: HTTP $httpCode\n";
}
?>
<body>
    <?php echo $Fibonachi ?>
</body>