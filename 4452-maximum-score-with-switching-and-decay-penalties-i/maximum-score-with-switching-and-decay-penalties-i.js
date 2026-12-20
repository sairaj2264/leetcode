/**
 * @param {number[][]} events
 * @param {number[][]} transitionCost
 * @param {number[]} decay
 * @return {number}
 */
var maxScore = function(events, transitionCost, decay) {
    const n = events.length;

    const dp = Array.from({ length: n + 1 }, () =>
        Array.from({ length: 3 }, () =>
            Array(n + 1).fill(null)
        )
    );

    function recurse(i, prev, k) {
        if (i === 0) {
            let a = events[i][0] + recurse(i + 1, 0, 1);
            let b = events[i][1] + recurse(i + 1, 1, 1);
            let c = events[i][2] + recurse(i + 1, 2, 1);

            return Math.max(a, b, c);
        }

        if (i >= n) {
            return 0;
        }

        if (dp[i][prev][k] !== null) {
            return dp[i][prev][k];
        }

        let maxx = -Infinity;

        for (let j = 0; j < 3; j++) {
            if (j === prev) {
                let score = -(decay[j] * k) 
                          + (events[i][j] + recurse(i + 1, j, k + 1));

                maxx = Math.max(maxx, score);
            } else {
                let score = -transitionCost[prev][j]
                          + (events[i][j] + recurse(i + 1, j, 1));

                maxx = Math.max(maxx, score);
            }
        }

        dp[i][prev][k] = maxx;

        return maxx;
    }

    return recurse(0, 0, 0);
};