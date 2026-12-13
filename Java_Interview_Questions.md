## Question 1: Implement a Java function to reverse a given list without using any built-in reverse method.

**Topic:** Array and List

**Difficulty:** Medium

### Problem
Implement a Java function named `reverseList` that takes a list of integers as input and returns a new list containing the elements of the input list in reverse order.

### Example
Input: `[1, 2, 3, 4]`
Expected Output: `[4, 3, 2, 1]`

### Approach
1. Create a new list to store the reversed elements.
2. Iterate through the input list from the end to the beginning.
3. For each element, add it to the new list.
4. Return the new list containing the reversed elements.

### Java Solution
```java
import java.util.ArrayList;
import java.util.List;

public class ReverseList {
    public static List<Integer> reverseList(List<Integer> inputList) {
        List<Integer> reversedList = new ArrayList<>();
        
        for (int i = inputList.size() - 1; i >= 0; i--) {
            reversedList.add(inputList.get(i));
        }
        
        return reversedList;
    }
}
```

### Dry Run
Let's consider the input list `[1, 2, 3, 4]`.
1. Initialize an empty list `reversedList`.
2. Start iterating from the last index (3) to the first index (0) of the input list.
3. For `i = 3`, add `inputList.get(3)` (4) to `reversedList`.
4. For `i = 2`, add `inputList.get(2)` (3) to `reversedList`.
5. For `i = 1`, add `inputList.get(1)` (2) to `reversedList`.
6. For `i = 0`, add `inputList.get(0)` (1) to `reversedList`.
7. After iterating through all elements, `reversedList` will contain `[4, 3, 2, 1]`.
8. Return `reversedList`.

### Complexity Analysis
- Time Complexity: O(n), where n is the size of the input list.
- Space Complexity: O(n), where n is the size of the input list, due to the additional list used for storing the reversed elements.


---

---

## Question 2: Implement a Java function to check if a number is prime.

**Topic:** Math and Conditional Statements

**Difficulty:** Easy

### Problem
Implement a Java function named `isPrime` that takes an integer as input and returns `true` if the number is prime, and `false` otherwise.

### Example
Input: `11`
Expected Output: `true`

### Approach
1. Check if the number is less than 2. If so, return `false`.
2. Check if the number is 2. If so, return `true`.
3. Iterate from 2 to the square root of the number (inclusive).
4. For each number, check if it divides the input number evenly. If it does, return `false`.
5. If none of the above conditions are met, return `true`.

### Java Solution
```java
public class PrimeChecker {
    public static boolean isPrime(int number) {
        if (number < 2) {
            return false;
        }
        if (number == 2) {
            return true;
        }
        for (int i = 2; i <= Math.sqrt(number); i++) {
            if (number % i == 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPrime(11)); // Expected output: true
    }
}
```

### Dry Run
Let's consider the input number `11`.
1. Check if `11` is less than 2. Since `11 > 2`, proceed.
2. Check if `11` is 2. Since `11 > 2`, proceed.
3. Check numbers from 2 to the square root of `11` (which is `3`).
   - For `i = 2`, `11 % 2 != 0`.
   - For `i = 3`, `11 % 3 != 0`.
4. Since none of the numbers divide `11` evenly, return `true`.

### Complexity Analysis
- Time Complexity: O(sqrt(n)), where n is the input number.
- Space Complexity: O(1), as the function uses a constant amount of extra space.
