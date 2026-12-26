<?php
/* Aryolas sitesini GitHub'daki "yayin" dalından çeker. cPanel Cron ile çalışır.
   Bu dosya public_html DIŞINDA durmalı: /home/KULLANICI/aryolas/guncelle.php
   Yalnızca kendi yüklediği dosyaları değiştirir veya siler. */
if (PHP_SAPI !== 'cli' && isset($_SERVER['REQUEST_METHOD'])) { http_response_code(403); exit; }
$KAYNAK = getenv('ARYOLAS_KAYNAK') ?: 'https://raw.githubusercontent.com/kadirgurel/aryolas-web/yayin';
$HEDEF  = getenv('ARYOLAS_HEDEF') ?: dirname(__DIR__) . '/public_html';
$DURUM  = __DIR__ . '/durum.json';

function bitir($m, $kod) { echo date('Y-m-d H:i:s') . " $m\n"; exit($kod); }
function indir($url) {
    // Depo özel ise okuma anahtarı bu klasörde anahtar.txt içinde durur.
    $b = ['User-Agent: aryolas-guncelle', 'Cache-Control: no-cache'];
    $a = __DIR__ . '/anahtar.txt';
    if (is_file($a)) $b[] = 'Authorization: Bearer ' . trim(file_get_contents($a));
    $c = curl_init($url);
    curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_HTTPHEADER => $b, CURLOPT_CONNECTTIMEOUT => 15, CURLOPT_TIMEOUT => 90, CURLOPT_FAILONERROR => true]);
    $v = curl_exec($c);
    if ($v === false) bitir("İndirilemedi: $url (" . curl_error($c) . ')', 1);
    return $v;
}
function guvenli($y) { return is_string($y) && $y !== '' && $y[0] !== '/' && strpos($y, '\\') === false && strpos($y, "\0") === false && !in_array('..', explode('/', $y), true); }

if (!is_dir($HEDEF)) bitir("Hedef klasör yok: $HEDEF", 1);
$kilit = fopen(__DIR__ . '/kilit', 'c');
if (!$kilit || !flock($kilit, LOCK_EX | LOCK_NB)) exit(0);

$yeni = json_decode(indir("$KAYNAK/surum.json"), true);
if (!is_array($yeni) || empty($yeni['dosyalar']['index.html'])) bitir('Sürüm listesi okunamadı, siteye dokunulmadı.', 1);
$eski = is_file($DURUM) ? json_decode(file_get_contents($DURUM), true) : [];
if (!is_array($eski)) $eski = [];

$gelen = [];
foreach ($yeni['dosyalar'] as $yol => $ozet) {
    if (!guvenli($yol)) bitir("Geçersiz dosya yolu: $yol", 1);
    $h = "$HEDEF/$yol";
    if (is_file($h) && hash_file('sha256', $h) === $ozet) continue;
    $v = indir("$KAYNAK/" . implode('/', array_map('rawurlencode', explode('/', $yol))));
    if (hash('sha256', $v) !== $ozet) bitir("Dosya listeyle uyuşmuyor, sonra yeniden denenecek: $yol", 1);
    $gelen[$yol] = $v;
}
// Buraya gelindiyse her dosya indi ve doğrulandı. Önce görseller ve stil, en son sayfalar yazılır.
uksort($gelen, function ($a, $b) { return (substr($a, -5) === '.html') - (substr($b, -5) === '.html'); });
foreach ($gelen as $yol => $v) {
    $h = "$HEDEF/$yol"; $k = dirname($h);
    if (!is_dir($k) && !mkdir($k, 0755, true)) bitir("Klasör açılamadı: $k", 1);
    $g = "$h.yeni";
    if (file_put_contents($g, $v) !== strlen($v)) { @unlink($g); bitir("Yazılamadı: $yol", 1); }
    chmod($g, 0644);
    if (!rename($g, $h)) bitir("Yerine konamadı: $yol", 1);
}
$silinen = 0;
foreach (array_keys(isset($eski['dosyalar']) && is_array($eski['dosyalar']) ? $eski['dosyalar'] : []) as $yol) {
    if (isset($yeni['dosyalar'][$yol]) || !guvenli($yol)) continue;
    if (is_file("$HEDEF/$yol") && unlink("$HEDEF/$yol")) { $silinen++; $k = dirname($yol); if ($k !== '.') @rmdir("$HEDEF/$k"); }
}
file_put_contents($DURUM, json_encode($yeni));
if ($gelen || $silinen) bitir(count($gelen) . " dosya güncellendi, $silinen dosya silindi.", 0);
