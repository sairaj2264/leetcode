class Solution {
    public long extremumRatioSum(int[] nums) {
        int n = nums.length;
        int max = 0;

        for (int x : nums) {
            max = Math.max(max, x);
        }

        int[][] left = buildSpans(nums, max, 1);
        int[][] right = buildSpans(nums, max, -1);

        long ans = 0;

        for (int i = 0; i < n; i++) {
            long total = (long) left[i][1] * right[i][1];
            ans += total;

            for (int k = 2; k < left[i].length; k++) {
                long below = (long) left[i][k] * right[i][k];

                if (below == total) {
                    break;
                }

                ans += total - below;
            }
        }

        return ans;
    }

    private int[][] buildSpans(int[] nums, int max, int dir) {
        int n = nums.length;
        int[][] spans = new int[n][];

        int[] smaller = new int[n];
        int[] greater = new int[n];

        int s = 0, g = 0;

        for (int i = dir == 1 ? 0 : n - 1;
             i >= 0 && i < n; i += dir) {

            int x = nums[i];

            while (s > 0 && nums[smaller[s - 1]] > x) {
                s--;
            }

            int boundary = s == 0
                ? (dir == 1 ? -1 : n)
                : smaller[s - 1];

            smaller[s++] = i;

            while (g > 0 && nums[greater[g - 1]] < x) {
                g--;
            }

            int width = Math.abs(i - boundary);

            spans[i] = new int[max / x + 1];
            spans[i][1] = width;

            for (int k = 2; k <= max / x; k++) {
                int target = k * x;
                int low = 0, high = g;

                while (low < high) {
                    int mid = (low + high) >>> 1;

                    if (nums[greater[mid]] >= target) {
                        low = mid + 1;
                    } else {
                        high = mid;
                    }
                }

                int distance = low == 0
                    ? width
                    : Math.abs(i - greater[low - 1]);

                spans[i][k] = Math.min(width, distance);
            }

            greater[g++] = i;
        }

        return spans;
    }
}