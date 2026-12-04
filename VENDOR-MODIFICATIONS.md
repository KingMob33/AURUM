# Vendor modifications

AURUM Public Alpha v0.1.0

Original upstream copyright, authorship and license
terms remain applicable. AURUM does not claim
authorship of the upstream components.

The following inventory records changes relative
to the locally cached declared upstream versions.
The vendored directories contain selected source
trees rather than complete upstream repositories.

## Modification inventory

| File | Upstream module | Version | Change |
|---|---|---|---|
| `blockchain/third_party/cosmos-sdk/x/bank/keeper/keeper.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/genutil/client/cli/gentx.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/genutil/client/cli/validate_genesis.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/client/cli/tx.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/keeper/aurum_collateral.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | ADDED |
| `blockchain/third_party/cosmos-sdk/x/staking/keeper/genesis.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/keeper/params.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/keeper/val_state_change.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/types/msg.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/cosmos-sdk/x/staking/types/params.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `identity/third_party/cosmos-sdk/x/bank/keeper/keeper.go` | `github.com/cosmos/cosmos-sdk` | v0.53.6 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/controller/keeper/aurum_ibc_lock_test.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | ADDED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/controller/keeper/msg_server.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/controller/types/params.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/host/keeper/aurum_ibc_lock_test.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | ADDED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/host/keeper/msg_server.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/27-interchain-accounts/host/types/params.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/transfer/keeper/aurum_ibc_lock_test.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | ADDED |
| `blockchain/third_party/ibc-go/modules/apps/transfer/keeper/msg_server.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/apps/transfer/types/params.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/core/02-client/types/params.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `blockchain/third_party/ibc-go/modules/core/keeper/aurum_connection_lock_test.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | ADDED |
| `blockchain/third_party/ibc-go/modules/core/keeper/aurum_ibc_lock_test.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | ADDED |
| `blockchain/third_party/ibc-go/modules/core/keeper/msg_server.go` | `github.com/cosmos/ibc-go/v10` | v10.4.0 | MODIFIED |
| `mobile/engine/third_party/anet/interface_android.go` | `github.com/wlynxg/anet` | v0.0.5 | MODIFIED |

## Purpose of modifications

- Blockchain Cosmos SDK: native supply controls, mint restrictions, validator collateral enforcement, staking denomination and genesis validation.
- Identity Cosmos SDK: local bank keeper modification.
- IBC-Go: disable unsupported IBC functionality during the Public Alpha and test enforcement.
- anet: Android compatibility adjustment.

## Build and distribution

Modification notices do not alter runtime logic.
Independent builds may produce different binary hashes.
Desktop executable integrity pins must match the
actual trusted binaries used for packaging.
Do not disable integrity checks to accommodate
a locally rebuilt executable.

Generated mobile AAR and source JAR artifacts are
excluded from this source distribution.

This inventory is not a completed legal audit.
See THIRD-PARTY.md for remaining licensing work.
