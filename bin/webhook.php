<?php
/**
 * Docs webhook listener (docs.theahg.co.za/webhook)
 * Triggered by a push to ArchiveHeritageGroup/atom-extensions-catalog.
 *
 * The signing secret lives in a private file outside the web root and the
 * repository, never in source (the old literal was committed and must be
 * treated as public). Without that file every request is refused.
 * To enable: write a new random secret to SECRET_FILE (root:www-data, 0640) and
 * set the same value in the GitHub webhook settings.
 */

const SECRET_FILE    = '/var/lib/ahg-docs/webhook.secret';
const LOG_FILE       = '/var/log/heratio-docs-webhook.log';
const REQUEST_FILE   = '/var/lib/ahg-docs/queue/build.request';
const REPOSITORY     = 'ArchiveHeritageGroup/atom-extensions-catalog';
const ALLOWED_BRANCH = 'refs/heads/main';
const MAX_BODY       = 1048576;

function log_msg(string $msg): void
{
    // Log text is escaped so a payload value cannot forge log lines.
    @file_put_contents(LOG_FILE, '['.date('Y-m-d H:i:s').'] '.addcslashes($msg, "\0..\37").PHP_EOL, FILE_APPEND);
}

function refuse(int $code, string $text): void
{
    http_response_code($code);
    exit($text);
}

if ('POST' !== ($_SERVER['REQUEST_METHOD'] ?? '')) {
    refuse(405, 'Method Not Allowed');
}

// Fail closed: no secret file, no builds.
$secret = is_readable(SECRET_FILE) ? trim((string) file_get_contents(SECRET_FILE)) : '';
if (strlen($secret) < 32) {
    log_msg('REFUSED: webhook secret not configured');
    refuse(503, 'Webhook disabled');
}

if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > MAX_BODY) {
    refuse(413, 'Payload Too Large');
}
$payload = (string) file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if (strlen($payload) > MAX_BODY) {
    refuse(413, 'Payload Too Large');
}

$sigHeader = (string) ($_SERVER['HTTP_X_HUB_SIGNATURE_256'] ?? '');
if ('' === $sigHeader || !hash_equals('sha256='.hash_hmac('sha256', $payload, $secret), $sigHeader)) {
    log_msg('ERROR: missing or invalid signature');
    refuse(401, 'Unauthorized');
}

if ('push' !== ($_SERVER['HTTP_X_GITHUB_EVENT'] ?? '')) {
    refuse(202, 'Ignored: not a push');
}

$data = json_decode($payload, true);
if (!is_array($data) || REPOSITORY !== ($data['repository']['full_name'] ?? '') || ALLOWED_BRANCH !== ($data['ref'] ?? '')) {
    log_msg('Skipped: not '.REPOSITORY.' '.ALLOWED_BRANCH);
    refuse(202, 'Skipped');
}

// No sudo and no shell: the request is written to a file, and a systemd path unit
// runs the build as the unprivileged docsbuild account (one at a time). See
// stuff/catalog-build-worker.sh.
$request = json_encode([
    'after' => substr((string) ($data['after'] ?? ''), 0, 40),
    'delivery' => substr((string) ($_SERVER['HTTP_X_GITHUB_DELIVERY'] ?? ''), 0, 64),
    'at' => date('c'),
]);
if (false === @file_put_contents(REQUEST_FILE, $request)) {
    log_msg('ERROR: could not queue the build');
    refuse(500, 'Could not queue');
}
log_msg('Build queued: '.$request);

http_response_code(202);
header('Content-Type: application/json');
echo json_encode(['status' => 'queued']);
