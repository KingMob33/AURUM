# Publication gates — private review

- The working genesis and TLS trust certificate are intentionally absent. Do not disable pinning or edit the signed genesis. Existing client pins remain unchanged and must be reconciled with newly verified build outputs and an authorized network configuration.
- The standalone Windows chat needs an explicit `-relay` multiaddress. Desktop chat needs `AURUM_RELAY_MULTIADDR` and `AURUM_DIRECTORY_ORIGIN` set to trusted values. Android requires linker configuration for `aurum.local/chat-p2p.relayAddress` and `aurum.local/chat-p2p.directoryOrigin`, plus an authorized TLS certificate at `app/src/main/assets/directory-ca.crt`. The Android AAR must be rebuilt; it is not included.
- Previously public DNS gateway/API defaults are retained for review; confirm authorization and verify that they do not expose a domestic IP.
- SDK key-related test files and binary test database require upstream provenance verification before distribution. Do not publish unreviewed fixtures or any actual key material. Review SDK asset metadata and all other binary resources.
- Original AURUM license selected: Apache-2.0. Root LICENSE and NOTICE added. Dependency redistribution review, upstream attribution and prominent notices in modified upstream files remain pending. Cosmos SDK license retained in both copies.
- Go 1.26.10 / 1.27.4, .NET Framework Windows build and Android SDK 36/Gradle build must be run independently. Run all tests, check clean install, new hashes, receipt/retry tests and signing. Do not overwrite the running services or existing keys.
- Do not publish this review archive or its Git history. Stage only audited files into a fresh repo, inspect staged contents and use pseudonymous author metadata.

## Internal audit checkpoint - 2026-12-04

The integrated candidate and cleaned publication tree
have passed their scheduled compilation checks.

See PUBLIC-ALPHA.md for actual coverage and remaining
limitations. This checkpoint does not waive earlier
security requirements or constitute independent audit
approval.

Publication authorization and binary distribution
remain separate decisions.
