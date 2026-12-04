# AURUM Network - Public Alpha v0.1.0

Status: experimental source-code release candidate.

AURUM is an experimental Layer 1 blockchain and
peer-to-peer communication ecosystem.

## Current protocol

- Native asset: AUR.
- Base denomination: uaur.
- Precision: 8 decimal places.
- Native supply cap: 1,000,000 AUR.
- Transaction fee burn: 25%, rounded down in base units.
- Minimum validator self-delegation: 5,000 AUR.
- Consensus: CometBFT with a modified Cosmos SDK.
- Current development network: aurum-devnet-4.

The development network uses experimental parameters.
The accelerated reward schedule is for development
testing and is not an approved mainnet schedule.

These sources are not authorization to upgrade the
existing development network.

## Components

- Blockchain and validator software.
- Windows desktop wallet.
- Android wallet and communication engine.
- Peer-to-peer encrypted messaging.
- Wallet-linked identity certificates.
- Directory and relay services.
- Experimental explorer.

Message content is handled off-chain.
The blockchain is not a public message archive.

## Verification performed

Internal development testing included:

- Native supply cap and mint restrictions.
- Fee burning and reward accounting.
- Minimum validator collateral enforcement.
- Validator downtime, jailing and recovery.
- Genesis validation and export/import.
- Restrictions on unsupported IBC operations.
- Wallet signing and address validation.
- Identity certificates and contact renewal.
- Relay-only transport restrictions.
- Message delivery and encrypted recovery.
- Directory HTTP handler regression tests.

The integrated release candidate passed:

- 62 Go top-level tests.
- 62 Go subtests.
- 11 Python Directory tests.
- Four Windows Go builds.
- Three Linux AMD64 cross-builds.
- Windows wallet build and integrity checks.
- Android AAR and isolated debug APK builds.

Four extended Cosmos SDK simulations were skipped.

The cleaned publication source tree was subsequently
compiled successfully on the same development machine.

## Security and limitations

This is not an independent security audit.

The following items remain open:

- Full Linux runtime validation.
- Independent reproducible builds.
- Full desktop graphical runtime testing.
- Android physical-device testing.
- Production Android release signing.
- Operational chat endpoint configuration.
- End-to-end Directory testing with the real signer.
- Dependency vulnerability and complete license review.
- Mainnet economic and operational validation.

Directory regression tests use a simulated signer.
The identity signer was tested separately.

Android audit APKs are debug builds and are not
approved for public binary distribution.

Desktop integrity checks must remain enabled.
Locally rebuilt engines may have different hashes.
Only verified engines may be used when preparing
a new desktop package.

The development network is not a production mainnet.
Do not use this software to protect significant funds.

## Unsupported or experimental functionality

IBC functionality is intentionally restricted during
this alpha.

Permanent on-chain chat licensing, independent relay
reward accounting and advanced privacy capabilities
are not represented as completed production services.

Future roadmap concepts are not included as completed
features of this release.

## Privacy

AURUM does not claim complete anonymity.

Transport encryption does not prevent all metadata
disclosure. Relay operators and network infrastructure
may observe connection-related information.

Financial transactions on the current blockchain
are not private by default.

## Licensing

Original AURUM contributions are licensed under
Apache License 2.0.

Third-party components retain their original licenses,
copyright and attribution.

See LICENSE, NOTICE, AUTHORS.md, THIRD-PARTY.md
and VENDOR-MODIFICATIONS.md.

## Publication scope

This candidate is intended for source publication only.

No production-ready installers, live credentials,
personal wallets or private operational backups are
included intentionally.

Publication does not imply approval for mainnet,
financial investment or production deployment.

No guarantee of security or economic value is made.
