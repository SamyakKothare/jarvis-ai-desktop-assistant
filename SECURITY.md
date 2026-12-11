# Security Policy

## Supported project

This is a personal Windows desktop assistant project. Security reports should identify the affected component, version/commit, impact, and safe reproduction steps.

## Reporting a vulnerability

Please do not publish credentials, private memory, recordings, or exploit details in a public issue. Contact the repository owner privately through GitHub's security reporting feature when enabled.

## Never commit

- API keys, access tokens, passwords, cookies, certificates, or private keys.
- `.env` files or local credential stores.
- Personal memory vaults, private notes, transcripts, recordings, or unredacted logs.
- Machine-specific configuration containing usernames or private paths.
- Downloaded model weights, local caches, or installers.

If a credential is exposed, revoke or rotate it immediately. Deleting the value in a later commit does not invalidate the exposed credential.

## Responsible use

Use the assistant only on systems and accounts you own or are authorized to access. Review tool permissions before enabling file, shell, or system-control actions.
