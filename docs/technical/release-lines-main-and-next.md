# Releasing AHG Extensions for AtoM: main and next

## Technical manual

Who this is for: the operator who runs `bin/release` in atom-ahg-plugins, atom-framework and atom-extensions-catalog.

## The two lines

| Branch | What it is | Who runs it | Versions |
|--------|------------|-------------|----------|
| `main` | The stable line | PSIS and every client site | v3.121.x (plugins), v2.19.x (framework), v1.13.x (catalogue) |
| `next` | The development line for the next major, released at the end of March 2027 | Nobody: test machines and worktrees only | pre-releases v4.0.0-next.N, v3.0.0-next.N, v1.14.0-next.N |

: The two release lines

On `main` only defect, security, hardening and conformance fixes are released while the feature freeze holds. On `next`, features from the approved roadmap (`docs/roadmap-next.md` in atom-ahg-plugins) are released as pre-releases.

## What bin/release checks first

Before it changes anything, `bin/release` in each repository runs these checks in order. A refusal leaves the checkout untouched.

1. **Branch** (`atom-framework/bin/release-branch-check`). Only `main` or `next` may release. A release from `next` is refused when the checkout sits inside an AtoM site (its parent folder holds AtoM's `symfony` script), because nothing from `next` may reach a running site.
2. **Feature freeze** (`/usr/share/nginx/workbench/bin/release-freeze-check`, told the branch). On `main`: patches only, and the message must not describe a feature. On `next`: the message must name its roadmap item, as an issue number (`#239`) or the word `roadmap`.
3. **CI** (`atom-framework/bin/release-ci-check`). The last release on the same branch must be green on GitHub.
4. **security.yml guard** (plugins only).

## Releasing from main

As before, from the checkout:

```
cd /usr/share/nginx/archive/atom-ahg-plugins
./bin/release patch "Short description of the fix"
```

## Releasing from next

Release `next` from a worktree, never from the PSIS checkout:

```
git -C /usr/share/nginx/archive/atom-ahg-plugins worktree add ~/wt/next-plugins next   # once
ln -s /usr/share/nginx/archive/atom-ahg-plugins/bin/release ~/wt/next-plugins/bin/release   # plugins only, once
cd ~/wt/next-plugins
./bin/release patch "Museum procedures: insurance and indemnity form (#239)"
```

- The release type is ignored on `next`: every release is the next pre-release number, for example `v4.0.0-next.1`, then `v4.0.0-next.2`.
- The plugins `bin/release` is not tracked in git, so a plugins worktree uses a link to the PSIS copy. The framework and catalogue carry their own `bin/release` on `next`.
- From a worktree, the scripts find the framework's checks in `/usr/share/nginx/archive/atom-framework`.
- GitHub release pages for `next` are marked as pre-releases. The framework pipeline does not build packages or Docker images for `next` tags.
- Do not close issues on a `next` release: the feature reaches users only with the major release.

## Keeping next up to date

After every release on `main`, merge `main` into `next` within one working day, as a merge commit. When `version.json` conflicts, keep the `next` version. `next` is never merged into `main` before the major release.
