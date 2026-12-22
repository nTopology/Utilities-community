#!/usr/bin/env node
// Fail a PR that changes a package's downloadable files without bumping its
// manifest `version` (or `releaseTag`).
//
// Why: publish-releases.js keys each GitHub Release on the release tag, which
// is derived from the version (`<slug>-v<version>`). If the tag already exists
// the package is skipped, so new files under an old version never reach the
// Download button - visitors silently keep getting the old file.
//
// Usage: node scripts/check-version-bumps.js <base-ref>
//   (or BASE_SHA=<sha> node scripts/check-version-bumps.js)
// Compares <base-ref>...HEAD. Needs full git history (fetch-depth: 0 in CI).
// Exits 0 with a note when no base is given, so local runs don't break.

const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..');
const BASE = process.argv[2] || process.env.BASE_SHA || '';

// Files that don't go into the release asset (same lists as
// publish-releases.js / build-data.js). Changing these needs no version bump.
const META = new Set(['manifest.json', 'readme.md', 'license', 'license.md', 'license.txt', '.gitkeep', '.ds_store']);
const COVER_EXTS = ['.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif'];
const isCover = (name) => ['cover', 'preview'].some(b => COVER_EXTS.some(e => name === b + e));

function git(args) {
  return execFileSync('git', args, { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
}

// Manifest at a given ref, or null if the file doesn't exist there.
function manifestAt(ref, folder) {
  try {
    return JSON.parse(git(['show', `${ref}:${folder}/manifest.json`]));
  } catch (e) {
    return null;
  }
}

function main() {
  if (!BASE) {
    console.log('No base ref given (arg or BASE_SHA). Skipping version-bump check.');
    return;
  }

  const changed = git(['diff', '--name-only', '--no-renames', `${BASE}...HEAD`, '--', 'packages/'])
    .split('\n').filter(Boolean);

  // packages/<author>/<slug>/<file...> -> folder -> payload files changed
  const payloadByFolder = new Map();
  for (const file of changed) {
    const parts = file.split('/');
    if (parts.length < 4 || parts[1].startsWith('_')) continue; // _schema etc.
    const folder = parts.slice(0, 3).join('/');
    const inner = parts.slice(3).join('/');
    const top = parts[3].toLowerCase();
    // Only top-level meta/cover files are excluded; anything in a subfolder
    // is payload (Connector/Bundle zips include subfolders).
    if (parts.length === 4 && (META.has(top) || isCover(top))) continue;
    if (!payloadByFolder.has(folder)) payloadByFolder.set(folder, []);
    payloadByFolder.get(folder).push(inner);
  }

  const errors = [];
  for (const [folder, files] of payloadByFolder) {
    const before = manifestAt(BASE, folder);
    const after = manifestAt('HEAD', folder);
    if (!before || !after) continue; // new or deleted package: nothing to compare
    // A manifest-named cover image is display-only too.
    const cover = String(after.coverImage || '').toLowerCase();
    const payload = files.filter(f => f.toLowerCase() !== cover);
    if (payload.length === 0) continue;
    if (before.version === after.version && before.releaseTag === after.releaseTag) {
      errors.push({ folder, version: after.version, files: payload });
    }
  }

  if (errors.length === 0) {
    console.log(`Version-bump check passed (${payloadByFolder.size} package(s) with changed files).`);
    return;
  }
  for (const e of errors) {
    const msg = `${e.folder}: files changed (${e.files.join(', ')}) but version is still ${e.version}. ` +
      `Bump "version" in manifest.json, or the Download button keeps serving the old file.`;
    // GitHub Actions annotation, pinned to the manifest in the PR diff view.
    console.log(`::error file=${e.folder}/manifest.json::${msg}`);
  }
  process.exit(1);
}

main();
