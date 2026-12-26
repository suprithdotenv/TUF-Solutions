class Solution {
    *factorial(n) {
        if (n === 0) {
            yield 1;
            return;
        }
        let result = 1;
        for (let i = 1; i <= n; i++) {
            result *= i;
            yield result;
        }
    }
}