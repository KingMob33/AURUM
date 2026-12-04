# Targeted privacy review — 2 December 2026

Private review candidate only. Not authorized for GitHub, deployment, or public distribution.

## Changes made

- Excluded the exact operational genesis and TLS certificate, leaving original trust pins intact. No live configuration or service was changed.
- Removed hard-coded relay IP and peer address from Windows and Android chat source. Desktop directory origin and relay must be explicitly supplied. Android needs build-time configuration; standalone chat requires an explicit relay flag.
- Replaced operational test wallet/peer references in six test files across Windows chat, Android, identity and relay. Android historical transaction replaced with a synthetic, signed golden vector. The old serialization hash and signature were checked independently before generating and verifying the replacement signature and hash using Python cryptography. Full Go tests still pending.
- Included the Gradle wrapper JAR after verifying its SHA-256. Copied the original Cosmos SDK license into the identity SDK copy.
- Preserved the author pseudonym, original manifesto, upstream notices, and all existing verification checks. No private original Git history is included.

## Checks run

- Targeted byte scan across all candidate files for known private IPv4/IPv6 references, account names, and known operational wallet and peer identifiers: no matches. This does not exclude unknown secrets, encoded data or metadata.
- Python syntax checks passed for directory and explorer. Modified Go files were formatted/parsed with gofmt. This is not a Go build or test result.
- Five files contain private-key PEM markers in vendored SDK tests (including a LevelDB fixture). They remain in this PRIVATE candidate for provenance review; no assertion is made that they are safe to distribute. Other binary fixtures/assets remain to be audited.
- No symlinks were found. The actual private genesis and TLS certificate are absent. Gradle wrapper SHA-256 matches the recorded input.

## Blockers

See RELEASE-GATES.md. In particular, the currently available Go version here is 1.23.2, below the pinned 1.26.10 and 1.27.4 toolchains; Windows and Android builds were not run. A public-safe network bootstrap, verified trust material, upstream license/notice and fixture verification and clean builds/installation remain required. The existing devnet must not be changed just to prepare a repository.
