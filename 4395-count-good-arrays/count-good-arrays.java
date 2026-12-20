class Solution {
    public int countGoodArrays(int[] nums) {
        int n = nums.length;
        long MOD = 1_000_000_007;

        int[] zanireloth = nums.clone();
        nums = zanireloth;

        for (int i = 1; i < n; i++) {
            nums[i] = Math.min(nums[i], nums[i - 1] + 1);
        }

        for (int i = n - 2; i >= 0; i--) {
            nums[i] = Math.min(nums[i], nums[i + 1] + 1);
        }

        long[] suffix = new long[n + 1];
        suffix[n] = 1;

        for (int i = n - 1; i >= 0; i--) {
            suffix[i] = (suffix[i + 1] * nums[i]) % MOD;
        }

        long total = suffix[0];
        long invalid = 0;

        long[] prefix = new long[102];

        for (int x = 1; x <= nums[0]; x++) {
            prefix[x] = 1;
        }

        for (int i = 0; i < n - 1; i++) {
            long[] nextPrefix = new long[102];

            for (int x = 1; x <= nums[i]; x++) {
                int lower = Math.max(1, x - 1);
                int upper = Math.min(nums[i + 1], x + 1);

                int valid = Math.max(0, upper - lower + 1);
                int invalidNext = nums[i + 1] - valid;

                long count = (prefix[x] * invalidNext) % MOD;

                invalid = (invalid + count * suffix[i + 2]) % MOD;
            }

            for (int x = 1; x <= nums[i + 1]; x++) {
                nextPrefix[x] = (
                    prefix[x - 1] +
                    prefix[x] +
                    prefix[x + 1]
                ) % MOD;
            }

            prefix = nextPrefix;
        }

        return (int) ((total - invalid + MOD) % MOD);
    }
}