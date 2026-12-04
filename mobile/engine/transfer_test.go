package engine

import (
	"crypto/sha256"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	secp "github.com/decred/dcrd/dcrec/secp256k1/v4"
	"github.com/decred/dcrd/dcrec/secp256k1/v4/ecdsa"
	"strings"
	"testing"
)

func verifyTransferSignature(t *testing.T, pub, doc, sig []byte) {
	t.Helper()
	p, e := secp.ParsePubKey(pub)
	if e != nil {
		t.Fatal(e)
	}
	if len(sig) != 64 {
		t.Fatal("signature length")
	}
	var r, s secp.ModNScalar
	if r.SetByteSlice(sig[:32]) || s.SetByteSlice(sig[32:]) || r.IsZero() || s.IsZero() || s.IsOverHalfOrder() {
		t.Fatal("invalid or high-S scalar")
	}
	h := sha256.Sum256(doc)
	if !ecdsa.NewSignature(&r, &s).Verify(h[:], p) {
		t.Fatal("signature verification failed")
	}
}

// Synthetic signed fixture, generated with public test-only scalar 10001. Never fund either test address.
func TestTransferSyntheticGolden(t *testing.T) {
	from := "aur1patpu7xakt0k7zv63wwkjfqp5lrjz5tph28hnz"
	to := "aur19wx4kydjyk36lkngeavqua60mhvvrudzly6rnt"
	pub, _ := base64.StdEncoding.DecodeString("Att0MhELqBS/5jcd39A7pVS1WFSKqQ6BuOFCEyFlYGWo")
	sig, _ := base64.StdEncoding.DecodeString("93T3jZjfzPEVHARJIoyLxcmgfYRRGzqeLfzjlw6HB5EUwsXMUvOQtd3yz6LrTHogXj5Pw/+ozcVDG4xVdzTPvg==")
	if !validTransferAddress(from) || !validTransferAddress(to) || walletAddress(pub) != from {
		t.Fatal("address mismatch")
	}
	body, auth := transferParts(from, to, "10000000", pub, 5, 0)
	h := sha256.Sum256(transferRaw(body, auth, sig))
	if strings.ToUpper(hex.EncodeToString(h[:])) != "98A035149D09A717F4B277E0EDF7C9BE049CC31898A644D78E32BB59FC671A9E" {
		t.Fatalf("synthetic golden hash mismatch: %x", h)
	}
	verifyTransferSignature(t, pub, transferSignDoc(body, auth, 13), sig)
}
func TestTransferLocal(t *testing.T) {
	// Public BIP39 vector from wallet_test.go; NEVER fund this wallet.
	from := "aur19rl4cm2hmr8afy4kldpxz3fka4jguq0a69v8uw"
	to := "aur19wx4kydjyk36lkngeavqua60mhvvrudzly6rnt"
	result, e := SignTransfer(testMnemonic, from, to, "1", "0", "0", "80000")
	if e != nil {
		t.Fatal(e)
	}
	var out map[string]string
	if e = json.Unmarshal([]byte(result), &out); e != nil {
		t.Fatal(e)
	}
	if out["timeout_height"] != "80030" {
		t.Fatal("timeout")
	}
	raw, e := base64.StdEncoding.DecodeString(out["tx_bytes"])
	if e != nil {
		t.Fatal(e)
	}
	k, e := walletKey(testMnemonic)
	if e != nil {
		t.Fatal(e)
	}
	defer k.Zero()
	pub := k.PubKey().SerializeCompressed()
	body, auth := transferParts(from, to, "1", pub, 0, 80030)
	if len(raw) < 64 || string(raw) != string(transferRaw(body, auth, raw[len(raw)-64:])) {
		t.Fatal("wrong TxRaw")
	}
	verifyTransferSignature(t, pub, transferSignDoc(body, auth, 0), raw[len(raw)-64:])
	h := sha256.Sum256(raw)
	if strings.ToUpper(hex.EncodeToString(h[:])) != out["txhash"] {
		t.Fatal("hash")
	}
	for _, v := range []string{"0", "-1", "01", "1.2", "100000000000001"} {
		if _, e = SignTransfer(testMnemonic, from, to, v, "0", "0", "1"); e == nil {
			t.Fatal("invalid amount accepted")
		}
	}
	if _, e = SignTransfer(testMnemonic, from, to[:41]+"q", "1", "0", "0", "1"); e == nil {
		t.Fatal("bad checksum accepted")
	}
	if _, e = SignTransfer(testMnemonic, to, from, "1", "0", "0", "1"); e == nil {
		t.Fatal("wrong source accepted")
	}
	if _, e = SignTransfer(testMnemonic, from, to, "1", "0", "0", "0"); e == nil {
		t.Fatal("zero height accepted")
	}
	if _, e = SignTransfer(testMnemonic, from, to, "1", "0", "01", "1"); e == nil {
		t.Fatal("bad sequence accepted")
	}
}
