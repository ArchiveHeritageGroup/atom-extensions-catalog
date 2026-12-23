# Releasing AHG Extensions for AtoM: main and the major branch

## Technical manual

Who this is for: the operator who runs `bin/release` in atom-ahg-plugins, atom-framework and atom-extensions-catalog.

## The two lines

| Branch | What it is | Who runs it | Versions |
|--------|------------|-------------|----------|
| `main` | The stable line | PSIS and every client site | v3.121.x (plugins), v2.19.x (framework), v1.13.x (catalogue) |
| `atom-plugins-4`, `atom-framework-3`, `atom-catalogue-1.14` (the major branch) | The development line for the next major, released at the end of March 2027 | Nobody: test machines and worktrees only | pre-releases v4.0.0-dev.N, v3.0.0-dev.N, v1.14.0-dev.N |

: The two release lines

The major branch is named after the product and its major version; it was called `next` until 23 December 2026. Only `main` and the major branch exist on GitHub: feature and fix branches stay local.

On `main` only defect, security, hardening and conformance fixes are released while the feature freeze holds. On the major branch, features from the approved roadmap (`docs/roadmap-next.md` in atom-ahg-plugins) are released as pre-releases.

## What bin/release checks first

Before it changes anything, `bin/release` in each repository runs these checks in order. A refusal leaves the checkout untouched.

1. **Branch** (`atom-framework/bin/release-branch-check`). Only `main` or the repository's major branch may release. A release from the major branch is refused when the checkout sits inside an AtoM site (its parent folder holds AtoM's `symfony` script), because nothing from it may reach a running site.
2. **Feature freeze** (`/usr/share/nginx/workbench/bin/release-freeze-check`, told the line: `main` or `next`). On `main`: patches only, and the message must not describe a feature. On the major branch: the message must name its roadmap item, as an issue number (`#239`) or the word `roadmap`.
3. **CI** (`atom-framework/bin/release-ci-check`). The last release on the same branch must be green on GitHub.
4. **security.yml guard** (plugins only).

## Releasing from main

As before, from the checkout:

```
cd /usr/share/nginx/archive/atom-ahg-plugins
./bin/release patch "Short description of the fix"
```

## Releasing from the major branch

Release the major branch from its worktree, never from the PSIS checkout:

```
git -C /usr/share/nginx/archive/atom-ahg-plugins worktree add ~/wt/atom-plugins-4 atom-plugins-4   # once
ln -s /usr/share/nginx/archive/atom-ahg-plugins/bin/release ~/wt/atom-plugins-4/bin/release   # plugins only, once
cd ~/wt/atom-plugins-4
./bin/release patch "Museum procedures: insurance and indemnity form (#239)"
```

- The release type is ignored on the major branch: every release is the next pre-release number, for example `v4.0.0-dev.1`, then `v4.0.0-dev.2`.
- The plugins `bin/release` is not tracked in git, so a plugins worktree uses a link to the PSIS copy. The framework and catalogue carry their own `bin/release` on their major branch.
- From a worktree, the scripts find the framework's checks in `/usr/share/nginx/archive/atom-framework`.
- GitHub release pages for the major branch are marked as pre-releases. The framework pipeline does not build packages or Docker images for `-dev.` tags.
- Do not close issues on a major-branch release: the feature reaches users only with the major release.

## Keeping the major branch up to date

Fixes are made on `main` and released there, then copied forward: after every release on `main`, merge `main` into the major branch within one working day, as a merge commit. When `version.json` conflicts, keep the major branch's version. New features are built only on the major branch. The major branch is never merged into `main` before the major release.
