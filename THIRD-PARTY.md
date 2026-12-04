# Third-party licensing inventory — private review

This is an inventory, not a completed legal or security audit. Apache-2.0 applies to original AURUM contributions, not as a blanket relicensing of upstream material.

| Component | Observed version / material | Status |
|---|---|---|
| Cosmos SDK | v0.53.6 declared; local replacements in blockchain and identity | Apache-2.0 license files present in both copies; compare each copy with upstream and mark modified files; verify upstream notices and bundled material |
| secp256k1 | bundled under blockchain SDK | LICENSE and COPYING present; verify correspondence and preserve |
| Gradle Wrapper | bundled JAR | META-INF/LICENSE present; preserve archive and verify provenance |
| libp2p | v0.52.0 declared | dependency license inventory pending |
| go-multiaddr | v0.16.1 declared | dependency license inventory pending |
| QRCoder | 1.6.0 declared | license and redistribution review pending |
| Microsoft WebView2 | 1.0.3912.50 declared | applicable redistribution terms pending |
| ZXing core | 3.5.3 declared | license and notices review pending |
| Android Gradle plugin | 8.13.2 declared | tooling and redistribution review pending |
| Remaining direct/transitive dependencies and resources | see manifests and lockfiles | complete inventory and license review pending |

## Before publication

1. Compare vendored SDK source and fixtures with the exact upstream revision/version; keep upstream attribution and license texts. Mark modified upstream files as required by the applicable license.
2. Verify the five private-key marker files and other binary fixtures against authenticated upstream source; quarantine anything not established as safe.
3. Produce dependency inventories for actual source and binary distributions. Collect applicable licenses and notices, including any separately distributed runtime components.
4. Verify ownership/permission for project branding and any non-original resources. Do not attribute upstream work to the project founder.
5. Run independent builds and tests and verify publication gates in RELEASE-GATES.md.

Reference: https://www.apache.org/licenses/LICENSE-2.0 and https://www.apache.org/legal/apply-license

## Updated review checkpoint - 2026-12-04

Four local upstream dependency trees were compared
with the corresponding declared versions in the
development machine's Go module cache.

Nineteen modified upstream files and six added files
were identified and marked. See VENDOR-MODIFICATIONS.md.

Two missing secp256k1 license files in the identity
dependency tree were restored from matching upstream
references.

Targeted Windows dependency inventories found legal
files for all 79 Chat modules and all 78 Relay modules.

These checks establish local file correspondence
and license-file presence only. They do not establish
complete legal compliance or independently authenticated
upstream provenance.

External dependency terms and binary redistribution
obligations still require review.
