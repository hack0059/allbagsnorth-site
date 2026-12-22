<?php
// AllBagsNorth form handler: emails order questions, custom-team requests (with logo attachment)
// and newsletter signups to the owner.
$to = 'support@allbagsnorth.com';
$form = $_POST['form'] ?? '';
$back = $form === 'newsletter' ? '/' : ($form === 'custom' ? '/custom-team-hockey-bags' : '/order');

if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !empty($_POST['website'])) { // 'website' = honeypot
  header('Location: ' . $back); exit;
}
// Pre-checkout personalization record (name/number) — saved privately, matched to the store order later.
if (in_array($_POST['form'] ?? '', ['presale', 'presale_done'], true) && $_SERVER['REQUEST_METHOD'] === 'POST') {
  $ref = preg_replace('/[^A-Z0-9-]/', '', strtoupper((string)($_POST['ref'] ?? '')));
  if ($ref === '' || strlen($ref) > 20) { http_response_code(400); exit; }
  $dir = __DIR__ . '/_requests/presale';
  if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
  if (!file_exists(__DIR__ . '/_requests/.htaccess')) { @file_put_contents(__DIR__ . '/_requests/.htaccess', "Require all denied\nDeny from all\n"); }
  $file = "$dir/$ref.json";
  $f = fn($k, $m) => trim(mb_substr(preg_replace('/[\r\n\0]+/', ' ', (string)($_POST[$k] ?? '')), 0, $m));
  if ($_POST['form'] === 'presale' && !file_exists($file)) {
    $rec = ['ref' => $ref, 'started' => date('c'), 'checkout_returned' => null, 'team' => $f('team', 60), 'option' => $f('option', 60),
            'variant' => $f('variant', 60), 'quantity' => (int)$f('quantity', 3), 'name_on_bag' => strtoupper($f('pname', 18)), 'number' => $f('pnum', 2), 'phone' => $f('phone', 20)];
    if ($f('guards_variant', 60) !== '') {
      $rec['guards'] = ['variant' => $f('guards_variant', 60), 'size' => $f('guards_size', 10), 'text' => strtoupper($f('guards_text', 40)), 'quantity' => (int)$f('guards_qty', 3)];
    }
    @file_put_contents($file, json_encode($rec, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
  } elseif ($_POST['form'] === 'presale_done' && file_exists($file)) {
    $rec = json_decode((string)file_get_contents($file), true) ?: [];
    if (empty($rec['checkout_returned'])) { $rec['checkout_returned'] = date('c'); @file_put_contents($file, json_encode($rec, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE)); }
  }
  http_response_code(204); exit;
}

function clean($v, $max = 2000) { return trim(mb_substr(str_replace(["\r", "\0"], '', (string)$v), 0, $max)); }
function oneline($v, $max = 200) { return preg_replace('/[\r\n]+/', ' ', clean($v, $max)); }

$email = filter_var(oneline($_POST['email'] ?? ''), FILTER_VALIDATE_EMAIL);
if (!$email) { header('Location: ' . $back . '?error=1'); exit; }

$attachment = null; // [filename, mime, bytes]

if ($form === 'newsletter') {
  $subject = 'Newsletter signup: ' . $email;
  $body = "New newsletter signup on allbagsnorth.com\n\nEmail: $email\nDate: " . date('c') . "\n";
} elseif ($form === 'custom') {
  $fields = ['name' => 'Name', 'phone' => 'Phone', 'team' => 'Team / association', 'quantity' => 'Number of bags',
             'color1' => 'Bag color', 'color2' => 'Accent color (straps & trim; zippers black)',
             'personalization' => 'Name & number', 'bag_name' => 'Sample bag name', 'bag_number' => 'Sample bag number', 'needed_by' => 'Needed by', 'message' => 'Notes'];
  if ((int)($_POST['quantity'] ?? 0) < 10) { header('Location: ' . $back . '?error=min'); exit; }
  $body = "New CUSTOM TEAM bag request from allbagsnorth.com\n\nEmail: $email\n";
  foreach ($fields as $k => $label) { $body .= $label . ': ' . clean($_POST[$k] ?? '') . "\n"; }
  $subject = 'Custom team bag request: ' . oneline($_POST['team'] ?? '', 80) . ' (' . oneline($_POST['name'] ?? $email, 60) . ')';

  // Optional logo upload (max 10 MB; images, PDF, vector files)
  if (!empty($_FILES['logo']) && ($_FILES['logo']['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE) {
    $f = $_FILES['logo'];
    $ext = strtolower(pathinfo($f['name'] ?? '', PATHINFO_EXTENSION));
    $allowed = ['png' => 'image/png', 'jpg' => 'image/jpeg', 'jpeg' => 'image/jpeg', 'webp' => 'image/webp', 'gif' => 'image/gif',
                'svg' => 'image/svg+xml', 'pdf' => 'application/pdf', 'ai' => 'application/postscript', 'eps' => 'application/postscript'];
    if ($f['error'] !== UPLOAD_ERR_OK || !is_uploaded_file($f['tmp_name']) || $f['size'] > 10 * 1024 * 1024 || !isset($allowed[$ext])) {
      header('Location: ' . $back . '?error=file'); exit;
    }
    $safe = preg_replace('/[^A-Za-z0-9._-]/', '_', basename($f['name']));
    $attachment = [$safe ?: ('logo.' . $ext), $allowed[$ext], file_get_contents($f['tmp_name'])];
    $body .= "Logo: attached ($safe, " . round($f['size'] / 1024) . " KB)\n";
  } else {
    $body .= "Logo: not uploaded (ask the customer to email it)\n";
  }
} else {
  $fields = ['name' => 'Name', 'phone' => 'Phone', 'item' => 'Interested in', 'quantity' => 'Quantity', 'team' => 'Team / name on bag', 'colors' => 'Colors', 'needed_by' => 'Needed by', 'message' => 'Details'];
  $body = "New order question from allbagsnorth.com\n\nEmail: $email\n";
  foreach ($fields as $k => $label) { $body .= $label . ': ' . clean($_POST[$k] ?? '') . "\n"; }
  $subject = 'Order question from ' . oneline($_POST['name'] ?? $email, 80);
}

// Backup copy of every order/custom request in a private folder (not web-accessible) so requests
// are never lost if an email bounces or lands in spam. Read by the daily order check.
if ($form !== 'newsletter') {
  $dir = __DIR__ . '/_requests';
  if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
  if (!file_exists("$dir/.htaccess")) { @file_put_contents("$dir/.htaccess", "Require all denied\nDeny from all\n"); }
  $id = date('Ymd-His') . '-' . bin2hex(random_bytes(3));
  $rec = ['id' => $id, 'received' => date('c'), 'form' => $form, 'email' => $email, 'subject' => $subject, 'body' => $body, 'logo_file' => null];
  if ($attachment) {
    $rec['logo_file'] = "_requests/$id-" . $attachment[0];
    @file_put_contents("$dir/$id-" . $attachment[0], $attachment[2]);
  }
  @file_put_contents("$dir/$id.json", json_encode($rec, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE));
}

$from = "From: AllBagsNorth Website <no-reply@allbagsnorth.com>\r\nReply-To: $email\r\nMIME-Version: 1.0";
if ($attachment) {
  $b = 'abn_' . bin2hex(random_bytes(12));
  $headers = $from . "\r\nContent-Type: multipart/mixed; boundary=\"$b\"";
  $msg  = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n\r\n" . $body . "\r\n";
  $msg .= "--$b\r\nContent-Type: {$attachment[1]}; name=\"{$attachment[0]}\"\r\nContent-Transfer-Encoding: base64\r\n"
        . "Content-Disposition: attachment; filename=\"{$attachment[0]}\"\r\n\r\n" . chunk_split(base64_encode($attachment[2])) . "\r\n--$b--";
  $ok = mail($to, $subject, $msg, $headers);
} else {
  $ok = mail($to, $subject, $body, $from . "\r\nContent-Type: text/plain; charset=UTF-8");
}
header('Location: ' . $back . ($ok ? '?sent=1' : '?error=1'));
