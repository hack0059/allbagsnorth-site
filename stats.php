<?php
// AllBagsNorth private visit stats. site.js sends a beacon on each page view and on "Buy now" clicks.
// One JSON file per day (US Central) in _stats/, never public. No cookies, no IP addresses stored:
// a daily visitor is counted with a salted hash of IP + browser that changes every day.
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit; }
$ua = (string)($_SERVER['HTTP_USER_AGENT'] ?? '');
if ($ua === '' || preg_match('/bot|crawl|spider|slurp|preview|fetch|headless|lighthouse|pingdom|monitor|curl|wget|python|java\/|httpclient|scrapy|facebookexternalhit|embedly|whatsapp|bingpreview|gptbot|claude|perplexity|chatgpt|ccbot|bytespider|amazonbot|applebot/i', $ua)) {
  http_response_code(204); exit;
}
date_default_timezone_set('America/Chicago');
$dir = __DIR__ . '/_stats';
if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
if (!file_exists("$dir/.htaccess")) { @file_put_contents("$dir/.htaccess", "Require all denied\nDeny from all\n"); }
$saltFile = "$dir/.salt";
if (!file_exists($saltFile)) { @file_put_contents($saltFile, bin2hex(random_bytes(16))); }
$salt = (string)@file_get_contents($saltFile);

$cut = fn($v, $n) => mb_substr(preg_replace('/[^\w\-\/.:@ ]+/u', '', (string)$v), 0, $n);
$event = in_array($_POST['e'] ?? 'view', ['view', 'checkout'], true) ? $_POST['e'] : 'view';
$path = '/' . ltrim($cut(parse_url((string)($_POST['p'] ?? '/'), PHP_URL_PATH) ?? '/', 80), '/');
$path = preg_replace('/\.html$/', '', $path);
$ref = strtolower($cut($_POST['r'] ?? '', 60));
$src = strtolower($cut($_POST['s'] ?? '', 40));   // utm_source, e.g. a flyer QR code
$width = (int)($_POST['w'] ?? 0);
$day = date('Y-m-d');
$vid = substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . '|' . $ua . '|' . $day . '|' . $salt), 0, 12);

$file = "$dir/$day.json";
$fh = @fopen($file, 'c+');
if (!$fh) { http_response_code(204); exit; }
flock($fh, LOCK_EX);
$raw = stream_get_contents($fh);
$d = json_decode($raw ?: '', true) ?: ['date' => $day, 'views' => 0, 'visitors' => 0, 'checkout_clicks' => 0,
  'pages' => [], 'sources' => [], 'devices' => ['phone' => 0, 'tablet' => 0, 'computer' => 0], 'checkouts_by_page' => [], 'hours' => [], '_v' => []];
$inc = function (&$arr, $k, $n = 1) { $arr[$k] = ($arr[$k] ?? 0) + $n; };

if ($event === 'checkout') {
  $d['checkout_clicks']++;
  $inc($d['checkouts_by_page'], $path);
} else {
  $d['views']++;
  $inc($d['pages'], $path);
  $inc($d['hours'], date('H'));
  if (!isset($d['_v'][$vid])) {          // first page this visitor saw today
    $d['_v'][$vid] = 1;
    $d['visitors']++;
    $inc($d['devices'], $width && $width < 700 ? 'phone' : ($width && $width < 1100 ? 'tablet' : 'computer'));
    $source = $src !== '' ? "campaign: $src" : ($ref !== '' ? preg_replace('/^www\./', '', $ref) : 'direct / typed in');
    $inc($d['sources'], $source);
  }
}
arsort($d['pages']); arsort($d['sources']); ksort($d['hours']);
ftruncate($fh, 0); rewind($fh);
fwrite($fh, json_encode($d, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE));
fflush($fh); flock($fh, LOCK_UN); fclose($fh);
http_response_code(204);
