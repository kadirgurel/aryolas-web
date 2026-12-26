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
    curl_setopt_array($c, [CURLOPT_RETURNTRANSFER => true, CURLOPT_HTTPHEADER => $b, CURLOPT_CONNECTTIMEOUT => 15, CURLOPT_TIMEOUT => 90, CURLOPT_FAILONERROR => true, CURLOPT_FOLLOWLOCATION => false, CURLOPT_SSL_VERIFYPEER => true, CURLOPT_SSL_VERIFYHOST => 2]);
    $v = curl_exec($c);
    if ($v === false) bitir("İndirilemedi: $url (" . curl_error($c) . ')', 1);
    return $v;
}
function guvenli($y) { return is_string($y) && $y !== '' && $y[0] !== '/' && strpos($y, '\\') === false && strpos($y, "\0") === false && !in_array('..', explode('/', $y), true); }

// GitHub hesabı ele geçirilse bile hosting'e çalışan kod girmesin: yalnızca düz site dosyaları kabul edilir.
function izinli($y) {
    if ($y === '.htaccess') return true;
    foreach (explode('/', $y) as $p) if ($p === '' || $p[0] === '.') return false;
    if (preg_match('/\.(php\d?|phtml|phar|phps|cgi|pl|py|sh)(\.|$)/i', $y)) return false;
    return (bool) preg_match('/\.(html|css|js|svg|webp|avif|png|jpe?g|gif|ico|woff2|xml|txt|pdf)$/', $y);
}
// .htaccess sunucuyu yönetir; yalnızca bilinen zararsız satırlar geçer.
function htaccess_temiz($v) {
    foreach (preg_split('/\r\n|\r|\n/', $v) as $n => $s) {
        $s = trim($s);
        if ($s === '') continue;
        if (substr($s, -1) === '\\') return $n + 1;
        if ($s[0] === '#') continue;
        if (!preg_match('~^(ErrorDocument 404 /404\.html|DirectoryIndex index\.html|</?IfModule( mod_[a-z]+\.c)?>|RewriteEngine On|RewriteCond %\{(HTTPS|HTTP_HOST)\} \S+( \[NC\])?|RewriteRule \S+ - \[F(,NC)?\]|RewriteRule \S+ https://aryolas\.com\.tr/\$1 \[R=301,L\]|AddType (image/webp \.webp|image/svg\+xml \.svg|font/woff2 \.woff2)|ExpiresActive On|ExpiresByType [a-z]+/[a-z0-9+.-]+ "access plus \d+ [a-z]+"|AddOutputFilterByType DEFLATE( [a-z]+/[a-z0-9+.-]+)+|Header (always )?set [A-Za-z-]+ "[^"]*")$~', $s)) return $n + 1;
    }
    return 0;
}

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
    if (!izinli($yol)) bitir("UYARI: İzin verilmeyen dosya geldi, siteye dokunulmadı: $yol", 1);
    $h = "$HEDEF/$yol";
    if (is_file($h) && hash_file('sha256', $h) === $ozet) continue;
    $v = indir("$KAYNAK/" . implode('/', array_map('rawurlencode', explode('/', $yol))));
    if (hash('sha256', $v) !== $ozet) bitir("Dosya listeyle uyuşmuyor, sonra yeniden denenecek: $yol", 1);
    if ($yol === '.htaccess' && ($n = htaccess_temiz($v))) bitir("UYARI: .htaccess içinde tanınmayan ayar var (satır $n), siteye dokunulmadı.", 1);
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
// Bizim koymadığımız çalıştırılabilir dosya varsa bir kez haber ver. Silmez, yalnızca uyarır.
$yabanci = [];
try {
    foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator($HEDEF, FilesystemIterator::SKIP_DOTS), RecursiveIteratorIterator::LEAVES_ONLY, RecursiveIteratorIterator::CATCH_GET_CHILD) as $f) {
        $y = ltrim(substr($f->getPathname(), strlen($HEDEF)), '/');
        if (!isset($yeni['dosyalar'][$y]) && preg_match('/(\.(php\d?|phtml|phar|phps|cgi|pl|py|sh)(\.|$)|(^|\/)(\.htaccess|\.user\.ini|php\.ini)$)/i', $y)) $yabanci[] = $y;
    }
} catch (Exception $e) { }
sort($yabanci);
if ($yabanci && $yabanci !== (isset($eski['yabanci']) ? $eski['yabanci'] : [])) echo date('Y-m-d H:i:s') . " UYARI: Siteye ait olmayan dosyalar bulundu, siz koymadıysanız silin ve parolaları değiştirin:\n  " . implode("\n  ", $yabanci) . "\n";
$yeni['yabanci'] = $yabanci;
file_put_contents($DURUM, json_encode($yeni));
if ($gelen || $silinen) bitir(count($gelen) . " dosya güncellendi, $silinen dosya silindi.", 0);
