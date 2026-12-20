# Security

## Reporting a vulnerability

Report security problems privately through GitHub:
**Security → Report a vulnerability** in this repo
(<https://github.com/reuteras/reuteras.com/security/advisories/new>).
Don't open a public issue for them.

I'll answer within a week. This is a hobby project with one maintainer,
so there is no bug bounty.

## Scope

Only the latest version on `main` (what <https://reuteras.com> serves) is
supported. Relevant reports include script injection (XSS) and ways around
the Content-Security-Policy in `content/extras/_headers`.
