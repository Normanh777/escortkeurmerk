<?php
// Verwerkt het contact- en het aanmeldformulier van escortkeurmerk.nl en stuurt het bericht per e-mail door.
const ONTVANGER = 'info@escortkeurmerk.nl';                              // e-mailadres waar de berichten binnenkomen
const AFZENDER  = 'formulier@escortkeurmerk.nl';

function schoon($v) { return trim(str_replace(["\r", "\n", "\0"], ' ', (string)$v)); }
function terug($pad) { header('Location: ' . $pad, true, 303); exit; }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') terug('/contact/');
$soort = ($_POST['soort'] ?? '') === 'aanmelden' ? 'aanmelden' : 'contact';
$pagina = '/' . $soort . '/';
if (!empty($_POST['bedrijfswebsite'])) terug('/bedankt/');        // onzichtbaar veld: alleen robots vullen dit in

$velden = $soort === 'aanmelden'
  ? ['bureau' => 'Naam bureau', 'site' => 'Website', 'gemeente' => 'Gemeente van vestiging', 'vergunning' => 'Vergunningnummer',
     'steden' => 'Werkgebied', 'naam' => 'Contactpersoon', 'email' => 'E-mail', 'telefoon' => 'Telefoon', 'bericht' => 'Toelichting']
  : ['naam' => 'Naam', 'email' => 'E-mail', 'onderwerp' => 'Onderwerp', 'bericht' => 'Bericht'];
$verplicht = $soort === 'aanmelden' ? ['bureau', 'site', 'gemeente', 'vergunning', 'naam', 'email'] : ['naam', 'email', 'bericht'];

$email = schoon($_POST['email'] ?? '');
foreach ($verplicht as $v) if (trim((string)($_POST[$v] ?? '')) === '') terug($pagina . '?fout=1#formulier');
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || ONTVANGER === '') terug($pagina . '?fout=1#formulier');

$tekst = '';
foreach ($velden as $v => $label) {
  $w = $v === 'bericht' ? trim(substr((string)($_POST[$v] ?? ''), 0, 5000)) : substr(schoon($_POST[$v] ?? ''), 0, 300);
  if ($w !== '') $tekst .= $label . ': ' . $w . "\n";
}
$onderwerp = $soort === 'aanmelden' ? 'Aanmelding bureau: ' . substr(schoon($_POST['bureau']), 0, 80) : 'Contactformulier: ' . substr(schoon($_POST['naam']), 0, 80);
$kop = 'From: Escort Keurmerk <' . AFZENDER . ">\r\nReply-To: " . $email . "\r\nContent-Type: text/plain; charset=UTF-8";
$ok = mail(ONTVANGER, '=?UTF-8?B?' . base64_encode($onderwerp) . '?=', $tekst, $kop, '-f' . AFZENDER);
terug($ok ? '/bedankt/' : $pagina . '?fout=1#formulier');
