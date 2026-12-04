# Development build notes

These notes describe the internal development build
environment, not an independent reproducibility claim.

## Go

Tested toolchain: Go 1.27.4.

Run commands from the corresponding module directory.

Blockchain:

    go build -mod=readonly -trimpath ./cmd/aurumd

Identity:

    go build -mod=readonly -trimpath ./cmd/aurum-identity

Chat and Relay:

    go build -mod=readonly -trimpath .

Tests:

    go test -mod=readonly -count=1 ./...

Some integration tests require synthetic fixtures
and an explicitly configured test identity signer.
Extended simulations were not run in the audit.

Preserve go.mod, go.sum and local replacements.

## Windows desktop

The desktop application targets .NET Framework 4.8,
Windows x64 and C# 7.3.

From the desktop module:

    dotnet build AurumDesktop.csproj -c Release

This builds the graphical application only.

A complete operational package also needs trusted
engine binaries and verified deployment assets.

The embedded executable integrity pins must match
the specific trusted binaries supplied in the package.
Do not remove or bypass these checks.

## Android

Internal build environment:

- Java 21.
- Android SDK platform 36.
- Android NDK 28.2.13676358.
- Gradle Wrapper 8.13.
- Android Gradle Plugin 8.13.2.
- Android ARM64.
- Minimum Android API 26.

The generated AAR is intentionally not committed.

Configure the Android SDK locally and install the
compatible gomobile toolchain.

From mobile/engine, generate the AAR:

    gomobile bind -target=android/arm64 -androidapi=26 -o aurum.aar ./mobile

Place aurum.aar in mobile/app/libs.

From the mobile directory on Windows:

    gradlew.bat :app:assembleDebug

Use a separate application ID for isolated testing.
Do not overwrite an existing wallet installation.

A default build does not include configured operational
chat endpoints. A production Android release requires
additional configuration, testing and release signing.

Never commit Android signing keys or local.properties.

## Build security

Use verified dependency sources and checksums.

The Gradle Wrapper JAR and distribution checksum
were checked during internal release preparation.

The internal builds used an already populated local
dependency cache. Fresh installations may require
dependency downloads.

Do not disable integrity verification to make a build
or package pass.
