<?php
// AllBagsNorth form handler: emails order questions and newsletter signups to the owner.
$to = 'support@allbagsnorth.com';
$back = ($_POST['form'] ?? '') === 'newsletter' ? '/' : '/order';

if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !empty($_POST['website'])) { // 'website' = honeypot
  header('Location: ' . $back); exit;
}
function clean($v, $max = 2000) { return trim(mb_substr(str_replace(["\r", "\0"], '', (string)$v), 0, $max)); }

$email = filter_var(clean($_POST['email'] ?? '', 200), FILTER_VALIDATE_EMAIL);
if (!$email) { header('Location: ' . $back . '?error=1'); exit; }

if (($_POST['form'] ?? '') === 'newsletter') {
  $subject = 'Newsletter signup: ' . $email;
  $body = "New newsletter signup on allbagsnorth.com\n\nEmail: $email\nDate: " . date('c') . "\n";
} else {
  $fields = ['name' => 'Name', 'item' => 'Interested in', 'quantity' => 'Quantity', 'team' => 'Team / name on bag', 'colors' => 'Colors', 'needed_by' => 'Needed by', 'message' => 'Details'];
  $body = "New order question from allbagsnorth.com\n\nEmail: $email\n";
  foreach ($fields as $k => $label) { $body .= $label . ': ' . clean($_POST[$k] ?? '') . "\n"; }
  $subject = 'Order question from ' . clean($_POST['name'] ?? $email, 80);
}
$headers = "From: AllBagsNorth Website <no-reply@allbagsnorth.com>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8";
$ok = mail($to, $subject, $body, $headers);
header('Location: ' . $back . ($ok ? '?sent=1' : '?error=1'));
