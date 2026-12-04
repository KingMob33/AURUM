package app

import (
	"testing"
)

func TestAurumHalving(t *testing.T) {

	cases := []struct {
		height int64
		want   int64
	}{
		{0, 0},
		{1, 0},
		{2, 1250000000000},
		{21, 1250000000000},
		{22, 625000000000},
		{41, 625000000000},
		{42, 312500000000},
		{1282, 0},
	}

	for _, c := range cases {
		got := aurumBlockReward(c.height)

		if got != c.want {
			t.Fatalf(
				"height=%d reward=%d want=%d",
				c.height, got, c.want,
			)
		}
	}
}

func TestAurumRewardBudget(t *testing.T) {

	var total int64

	for epoch := int64(0); epoch < 64; epoch++ {

		var paid int64

		for i := int64(0); i < AurumHalvingBlocks; i++ {
			height := 2 + epoch*AurumHalvingBlocks + i
			reward := aurumBlockReward(height)

			if reward < 0 {
				t.Fatal("Negative reward")
			}

			paid += reward
		}

		expected := AurumRewardFund >> uint(epoch+1)

		if paid != expected {
			t.Fatalf(
				"epoch=%d paid=%d expected=%d",
				epoch, paid, expected,
			)
		}

		total += paid
	}

	if total > AurumRewardFund {
		t.Fatal("Reward fund exceeded")
	}

	t.Logf("Fund: %d", AurumRewardFund)
	t.Logf("Total scheduled: %d", total)
	t.Logf("Remaining dust: %d", AurumRewardFund-total)
}
