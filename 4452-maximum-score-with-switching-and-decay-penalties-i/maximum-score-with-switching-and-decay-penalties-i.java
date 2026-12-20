import java.util.Arrays;

class Solution {
    long[][][] dp;
    int[][] events;
    int[][] transitionCost;
    int[] decay;

    public long maxScore(int[][] events, int[][] transitionCost, int[] decay) {
        this.events = events;
        this.transitionCost = transitionCost;
        this.decay = decay;

        int n = events.length;

        dp = new long[n + 1][3][n + 1];

        for (int i = 0; i <= n; i++) {
            for (int j = 0; j < 3; j++) {
                Arrays.fill(dp[i][j], -1L);
            }
        }

        return recurse(0, 0, 0);
    }

    public long recurse(int i, int prev, int k) {
        if (i == 0) {
            long a = events[i][0] + recurse(i + 1, 0, 1);
            long b = events[i][1] + recurse(i + 1, 1, 1);
            long c = events[i][2] + recurse(i + 1, 2, 1);

            return Math.max(a, Math.max(b, c));
        }

        if (i >= events.length) {
            return 0;
        }

        if (dp[i][prev][k] != -1L) {
            return dp[i][prev][k];
        }

        long maxx = Long.MIN_VALUE;

        for (int j = 0; j < 3; j++) {
            if (j == prev) {
                long score = (-1L * decay[j] * k)
                           + (events[i][j] + recurse(i + 1, j, k + 1));

                maxx = Math.max(maxx, score);
            } else {
                long score = (-1L * transitionCost[prev][j])
                           + (events[i][j] + recurse(i + 1, j, 1));

                maxx = Math.max(maxx, score);
            }
        }

        dp[i][prev][k] = maxx;

        return maxx;
    }
}