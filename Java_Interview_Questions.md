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

---











































## Question 3: Write a Java program to calculate the sum of all prime numbers between 1 and a given limit using recursion.

**Topic:** Recursion

**Difficulty:** Medium

### Problem
Write a Java program named `sumOfPrimes` that takes an integer `limit` as input and returns the sum of all prime numbers between 1 and the given limit.

### Example
Input: `10`
Expected Output: `17`

### Approach
1. Define a helper method `isPrime` to check if a number is prime.
2. Define a recursive method `sumPrimes` that calls `isPrime` to check each number between 1 and the limit.
3. If a number is prime, add it to the sum.
4. Return the total sum of all prime numbers.

### Java Solution
```java
public class SumOfPrimes {
    public static int sumOfPrimes(int limit) {
        int sum = 0;
        for (int i = 2; i <= limit; i++) {
            if (isPrime(i)) {
                sum += i;
            }
        }
        return sum;
    }

    public static boolean isPrime(int number) {
        if (number < 2) {
            return false;
        }
        for (int i = 2; i <= Math.sqrt(number); i++) {
            if (number % i == 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        int limit = 10;
        System.out.println(sumOfPrimes(limit)); // Expected output: 17
    }
}
```

### Dry Run
Let's consider the input limit `10`.
1. Initialize `sum` to 0.
2. Iterate from 2 to 10.
   - For `i = 2`, `isPrime(2) == true`, add 2 to `sum`.
   - For `i = 3`, `isPrime(3) == true`, add 3 to `sum`.
   - For `i = 4`, `isPrime(4) == false`.
   - For `i = 5`, `isPrime(5) == true`, add 5 to `sum`.
   - For `i = 6`, `isPrime(6) == false`.
   - For `i = 7`, `isPrime(7) == true`, add 7 to `sum`.
   - For `i = 8`, `isPrime(8) == false`.
   - For `i = 9`, `isPrime(9) == false`.
   - For `i = 10`, `isPrime(10) == false`.
3. After iterating through all numbers, `sum` will contain 17.
4. Return `sum`.

### Complexity Analysis
- Time Complexity: O(n * sqrt(n)), where n is the input limit.
- Space Complexity: O(1), as the function uses a constant amount of extra space.

---









































## Question 4: Implement a Java program to find the longest common prefix among a list of strings using recursion.

**Topic:** String manipulation, Recursion

**Difficulty:** Medium

### Problem
Implement a Java program named `findLongestCommonPrefix` that takes an array of strings as input and returns the longest common prefix among all the strings.

### Example
Input: `["flower", "flow", "flight"]`
Expected Output: `"fl"`

### Approach
1. Define a helper method `commonPrefix` that takes two strings and returns the common prefix.
2. Define a recursive method `findLongestCommonPrefix` that takes an array of strings and the current index.
3. If the array has only one string, return that string.
4. For each string, call `commonPrefix` with the current prefix and the next string.
5. Return the common prefix of the current prefix and the result of the recursive call.

### Java Solution
```java
import java.util.Arrays;

public class LongestCommonPrefix {
    public static String findLongestCommonPrefix(String[] strs) {
        if (strs == null || strs.length == 0) {
            return "";
        }
        return commonPrefix(strs, 0);
    }

    private static String commonPrefix(String[] strs, int index) {
        if (index == strs.length - 1) {
            return strs[index];
        }
        String prefix = commonPrefix(strs, index + 1);
        return strs[index].substring(0, Math.min(strs[index].length(), prefix.length())) == prefix ? prefix : prefix.substring(0, prefix.length() - 1);
    }

    public static void main(String[] args) {
        String[] strs = {"flower", "flow", "flight"};
        System.out.println(findLongestCommonPrefix(strs)); // Expected output: "fl"
    }
}
```

### Dry Run
Let's consider the input array `["flower", "flow", "flight"]`.
1. Initialize `prefix` to the first string in the array, `"flower"`.
2. Call `commonPrefix` with `prefix` and the second string `"flow"`.
   - Since the `commonPrefix` method checks for a common prefix, it finds the common prefix `"fl"`.
3. Call `commonPrefix` with `prefix` and the third string `"flight"`.
   - Since the `commonPrefix` method checks for a common prefix, it finds the common prefix `"fl"`.
4. After iterating through all strings, `prefix` will contain `"fl"`.
5. Return `prefix`.

### Complexity Analysis
- Time Complexity: O(n * m), where n is the number of strings and m is the average length of the strings.
- Space Complexity: O(1), as the function uses a constant amount of extra space.

---







































## Question 5: Implement a Java function to reverse a string using recursion.

**Topic:** String manipulation, Recursion

**Difficulty:** Medium

### Problem
Implement a Java function named `reverse` that takes a string as input and returns the reversed string.

### Example
Input: `"hello"`
Expected Output: `"olleh"`

### Approach
1. Define a helper method `reverseHelper` that takes the current index and the remaining substring.
2. Base case: If the index is greater than or equal to the length of the substring, return an empty string.
3. Recursive case: Call `reverseHelper` with the current index incremented by 1 and the substring excluding the current character.
4. Concatenate the current character with the result of the recursive call.

### Java Solution
```java
public class StringReverser {
    public static String reverse(String input) {
        if (input == null || input.isEmpty()) {
            return input;
        }
        return reverseHelper(input, 0, input.length());
    }

    private static String reverseHelper(String input, int start, int end) {
        if (start >= end) {
            return "";
        }
        char currentChar = input.charAt(start);
        return currentChar + reverseHelper(input, start + 1, end);
    }

    public static void main(String[] args) {
        String input = "hello";
        String reversed = reverse(input);
        System.out.println(reversed); // Expected output: "olleh"
    }
}
```

### Dry Run
Let's consider the input string `"hello"`.
1. Initialize `start` to 0, `end` to the length of the string, and `result` to an empty string.
2. Call `reverseHelper` with `start` as 0, `end` as 5, and `result` as an empty string.
   - Since `start` is less than `end`, call `reverseHelper` with `start` as 1, `end` as 5, and `result` as `"h"`.
     - Since `start` is less than `end`, call `reverseHelper` with `start` as 2, `end` as 5, and `result` as `"el"`.
       - Since `start` is less than `end`, call `reverseHelper` with `start` as 3, `end` as 5, and `result` as `"lo"`.
         - Since `start` is not less than `end`, return `"ol"`.
       - Concatenate `"ol"` with `"el"` to get `"elo"`.
     - Concatenate `"elo"` with `"h"` to get `"hello"`.
   - Concatenate `"hello"` with an empty string to get `"hello"`.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the input string.
- Space Complexity: O(n), where n is the length of the input string, due to the recursive call stack.

---





































## Question 6: Reverse a String Using Recursion

**Topic:** String manipulation, Recursion

**Difficulty:** Easy

### Problem
Implement a Java function named `reverse` that takes a string as input and returns the reversed string.

### Example
Input: `"hello"`
Expected Output: `"olleh"`

### Approach
1. Define a helper method `reverseHelper` that takes the current index and the remaining substring.
2. Base case: If the index is greater than or equal to the length of the substring, return an empty string.
3. Recursive case: Call `reverseHelper` with the current index incremented by 1 and the substring excluding the current character.
4. Concatenate the current character with the result of the recursive call.

### Java Solution
```java
public class StringReverser {
    public static String reverse(String input) {
        if (input == null || input.isEmpty()) {
            return input;
        }
        return reverseHelper(input, 0, input.length());
    }

    private static String reverseHelper(String input, int start, int end) {
        if (start >= end) {
            return "";
        }
        char currentChar = input.charAt(start);
        return currentChar + reverseHelper(input, start + 1, end);
    }

    public static void main(String[] args) {
        String input = "hello";
        String reversed = reverse(input);
        System.out.println(reversed); // Expected output: "olleh"
    }
}
```

### Dry Run
Let's consider the input string `"hello"`.
1. Initialize `start` to 0, `end` to the length of the string, and `result` to an empty string.
2. Call `reverseHelper` with `start` as 0, `end` as 5, and `result` as an empty string.
   - Since `start` is less than `end`, call `reverseHelper` with `start` as 1, `end` as 5, and `result` as `"h"`.
     - Since `start` is less than `end`, call `reverseHelper` with `start` as 2, `end` as 5, and `result` as `"el"`.
       - Since `start` is less than `end`, call `reverseHelper` with `start` as 3, `end` as 5, and `result` as `"lo"`.
         - Since `start` is not less than `end`, return `"ol"`.
       - Concatenate `"ol"` with `"el"` to get `"elo"`.
     - Concatenate `"elo"` with `"h"` to get `"hello"`.
   - Concatenate `"hello"` with an empty string to get `"hello"`.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the input string.
- Space Complexity: O(n), where n is the length of the input string, due to the recursive call stack.

---



































## Question 7: Implement a Java function to check if a string is a palindrome.

**Topic:** String manipulation

**Difficulty:** Easy

### Problem
Implement a Java function named `isPalindrome` that takes a string as input and returns `true` if the string is a palindrome and `false` otherwise.

### Example
Input: `"racecar"`
Expected Output: `true`

### Approach
1. Define a helper method `isPalindromeHelper` that takes the current index and the remaining substring.
2. Base case: If the index is greater than or equal to the length of the substring, return `true`.
3. Recursive case: Call `isPalindromeHelper` with the current index incremented by 1 and the substring excluding the current character.
4. Check if the first and last characters of the substring are the same. If not, return `false`.
5. Concatenate the first character with the result of the recursive call and the second character with the result of the recursive call.

### Java Solution
```java
public class PalindromeChecker {
    public static boolean isPalindrome(String input) {
        if (input == null || input.isEmpty()) {
            return true;
        }
        return isPalindromeHelper(input, 0, input.length());
    }

    private static boolean isPalindromeHelper(String input, int start, int end) {
        if (start >= end) {
            return true;
        }
        char firstChar = input.charAt(start);
        char lastChar = input.charAt(end - 1);
        if (firstChar != lastChar) {
            return false;
        }
        return isPalindromeHelper(input, start + 1, end - 1);
    }

    public static void main(String[] args) {
        String input = "racecar";
        boolean result = isPalindrome(input);
        System.out.println(result); // Expected output: true
    }
}
```

### Dry Run
Let's consider the input string `"racecar"`.
1. Initialize `start` to 0, `end` to the length of the string, and `result` to `true`.
2. Call `isPalindromeHelper` with `start` as 0, `end` as 5, and `result` as `true`.
   - Since `start` is less than `end`, call `isPalindromeHelper` with `start` as 1, `end` as 4, and `result` as `true`.
     - Since `start` is less than `end`, call `isPalindromeHelper` with `start` as 2, `end` as 3, and `result` as `true`.
       - Since `start` is not less than `end`, return `true`.
   - Since the `isPalindromeHelper` method returns `true` at this point, the entire string is a palindrome.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the input string.
- Space Complexity: O(n), where n is the length of the input string, due to the recursive call stack.

---

This question tests the ability to manipulate strings and apply recursion to solve a common programming problem.

---

































## Question 8: Implement a Java function to calculate the factorial of a given number using recursion.

**Topic:** Recursion, Factorial Calculation

**Difficulty:** Easy

### Problem
Implement a Java function named `calculateFactorial` that takes a non-negative integer as input and returns the factorial of that number.

### Example
Input: `5`
Expected Output: `120`

### Approach
1. Define a helper method `calculateFactorialHelper` that takes the current number and the result.
2. Base case: If the number is 0, return 1.
3. Recursive case: Call `calculateFactorialHelper` with the current number decremented by 1 and the result multiplied by the current number.
4. Return the result.

### Java Solution
```java
public class FactorialCalculator {
    public static int calculateFactorial(int number) {
        if (number == 0) {
            return 1;
        }
        return calculateFactorialHelper(number, 1);
    }

    private static int calculateFactorialHelper(int number, int result) {
        if (number == 0) {
            return result;
        }
        return calculateFactorialHelper(number - 1, result * number);
    }

    public static void main(String[] args) {
        int input = 5;
        int result = calculateFactorial(input);
        System.out.println(result); // Expected output: 120
    }
}
```

### Dry Run
Let's consider the input `5`.
1. Initialize `number` to 5, `result` to 1.
2. Call `calculateFactorialHelper` with `number` as 5, `result` as 1.
   - Since `number` is not 0, call `calculateFactorialHelper` with `number` as 4, `result` as 1 * 5 = 5.
     - Since `number` is not 0, call `calculateFactorialHelper` with `number` as 3, `result` as 5 * 4 = 20.
       - Since `number` is not 0, call `calculateFactorialHelper` with `number` as 2, `result` as 20 * 3 = 60.
         - Since `number` is not 0, call `calculateFactorialHelper` with `number` as 1, `result` as 60 * 2 = 120.
       - Since `number` is not 0, call `calculateFactorialHelper` with `number` as 0, `result` as 120 * 1 = 120.
     - Return 120.
   - Return 120.
3. Return 120.

### Complexity Analysis
- Time Complexity: O(n), where n is the input number.
- Space Complexity: O(n), where n is the input number, due to the recursive call stack.

---































## Question 9: Implement a Java function to calculate the sum of all elements in a given list using recursion.

**Topic:** Recursion, List Sum

**Difficulty:** Easy

### Problem
Implement a Java function named `calculateListSum` that takes a list of integers as input and returns the sum of all elements in that list.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `15`

### Approach
1. Define a helper method `calculateListSumHelper` that takes the current index and the list.
2. Base case: If the index is equal to the length of the list, return 0.
3. Recursive case: Call `calculateListSumHelper` with the current index incremented by 1 and the remaining list.
4. Add the current element to the result of the recursive call.

### Java Solution
```java
import java.util.List;

public class ListSumCalculator {
    public static int calculateListSum(List<Integer> list) {
        if (list == null || list.isEmpty()) {
            return 0;
        }
        return calculateListSumHelper(list, 0);
    }

    private static int calculateListSumHelper(List<Integer> list, int index) {
        if (index == list.size()) {
            return 0;
        }
        int currentElement = list.get(index);
        return currentElement + calculateListSumHelper(list, index + 1);
    }

    public static void main(String[] args) {
        List<Integer> input = List.of(1, 2, 3, 4, 5);
        int result = calculateListSum(input);
        System.out.println(result); // Expected output: 15
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to 0.
2. Call `calculateListSumHelper` with `index` as 0 and `list` as `[1, 2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the list, call `calculateListSumHelper` with `index` as 1 and `list` as `[2, 3, 4, 5]`.
     - Since `index` is not equal to the length of the list, call `calculateListSumHelper` with `index` as 2 and `list` as `[3, 4, 5]`.
       - Since `index` is not equal to the length of the list, call `calculateListSumHelper` with `index` as 3 and `list` as `[4, 5]`.
         - Since `index` is not equal to the length of the list, call `calculateListSumHelper` with `index` as 4 and `list` as `[5]`.
           - Since `index` is equal to the length of the list, return 0.
         - Add 5 to the result of the recursive call and return 15.
       - Add 4 to the result of the recursive call and return 19.
     - Add 3 to the result of the recursive call and return 22.
   - Add 2 to the result of the recursive call and return 24.
2. Add 1 to the result of the recursive call and return 25.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the list.
- Space Complexity: O(n), where n is the length of the list, due to the recursive call stack.

---

This question tests the ability to manipulate lists and apply recursion to solve a common programming problem.

---





























## Question 10: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Medium

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---



























## Question 11: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Medium

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---

























## Question 12: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Medium

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---























## Question 13: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Medium

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---





















## Question 14: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---



















## Question 15: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---

















## Question 16: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---















## Question 17: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---













## Question 18: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question tests the ability to manipulate arrays and apply recursion to solve a common programming problem.

---











## Question 19: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---









## Question 20: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---







## Question 21: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---





## Question 22: Implement a Java function to find the maximum value in a given array using recursion.

**Topic:** Recursion, Array Maximum

**Difficulty:** Easy/Medium/Hard

### Problem
Implement a Java function named `findArrayMax` that takes an array of integers as input and returns the maximum value in that array.

### Example
Input: `[1, 2, 3, 4, 5]`
Expected Output: `5`

### Approach
1. Define a helper method `findArrayMaxHelper` that takes the current index and the array.
2. Base case: If the index is equal to the length of the array minus one, return the current element.
3. Recursive case: Call `findArrayMaxHelper` with the current index incremented by 1 and the remaining array.
4. Compare the current element with the result of the recursive call and return the maximum.

### Java Solution
```java
public class ArrayMaxFinder {
    public static int findArrayMax(int[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findArrayMaxHelper(array, 0);
    }

    private static int findArrayMaxHelper(int[] array, int index) {
        if (index == array.length - 1) {
            return array[index];
        }
        int result = findArrayMaxHelper(array, index + 1);
        return Math.max(array[index], result);
    }

    public static void main(String[] args) {
        int[] input = {1, 2, 3, 4, 5};
        int result = findArrayMax(input);
        System.out.println(result); // Expected output: 5
    }
}
```

### Dry Run
Let's consider the input `[1, 2, 3, 4, 5]`.
1. Initialize `index` to 0, `result` to the first element of the array (`1`).
2. Call `findArrayMaxHelper` with `index` as 1 and `array` as `[2, 3, 4, 5]`.
   - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 2 and `array` as `[3, 4, 5]`.
     - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 3 and `array` as `[4, 5]`.
       - Since `index` is not equal to the length of the array minus one, call `findArrayMaxHelper` with `index` as 4 and `array` as `[5]`.
         - Since `index` is equal to the length of the array minus one, return the current element (`5`).
       - Compare 5 with the result of the recursive call (`4`) and return 5.
     - Compare 4 with the result of the recursive call (`3`) and return 5.
   - Compare 3 with the result of the recursive call (`2`) and return 5.
2. Compare 2 with the result of the recursive call (`1`) and return 5.

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the array.
- Space Complexity: O(n), where n is the length of the array, due to the recursive call stack.

---

This question is designed to test the candidate's understanding of recursion, array manipulation, and problem-solving skills in a practical scenario.

---



## Question 23: Implement a Java function to reverse a string using recursion.

**Topic:** Recursion, String Manipulation

**Difficulty:** Medium

### Problem
Implement a Java function named `reverseString` that takes a string as input and returns the reversed version of the string.

### Example
Input: `"hello"`
Expected Output: `"olleh"`

### Approach
1. Define a helper method `reverseStringHelper` that takes the current index and the string.
2. Base case: If the index is equal to the length of the string minus one, return the empty string.
3. Recursive case: Call `reverseStringHelper` with the current index incremented by 1 and the substring from the current index to the end of the string.
4. Concatenate the result of the recursive call with the current character.

### Java Solution
```java
public class StringReverser {
    public static String reverseString(String str) {
        if (str == null || str.length() == 0) {
            return "";
        }
        return reverseStringHelper(str, 0);
    }

    private static String reverseStringHelper(String str, int index) {
        if (index == str.length() - 1) {
            return "";
        }
        String reversed = reverseStringHelper(str, index + 1);
        return reversed + str.charAt(index);
    }

    public static void main(String[] args) {
        String input = "hello";
        String result = reverseString(input);
        System.out.println(result); // Expected output: "olleh"
    }
}
```

### Dry Run
1. Initialize `index` to 0, `reversed` to the empty string.
2. Call `reverseStringHelper` with `index` as 1 and `str` as `"ello"`.
   - Since `index` is not equal to the length of the string minus one, call `reverseStringHelper` with `index` as 2 and `str` as `"llo"`.
     - Since `index` is not equal to the length of the string minus one, call `reverseStringHelper` with `index` as 3 and `str` as `"lo"`.
       - Since `index` is not equal to the length of the string minus one, call `reverseStringHelper` with `index` as 4 and `str` as `"o"`.
         - Since `index` is equal to the length of the string minus one, return the empty string.
       - Concatenate the result of the recursive call (`o`) with the current character (`o`).
     - Concatenate the result of the recursive call (`lo`) with the current character (`o`).
   - Concatenate the result of the recursive call (`llo`) with the current character (`o`).
2. Concatenate the result of the recursive call (`ello`) with the current character (`e`).

### Complexity Analysis
- Time Complexity: O(n), where n is the length of the string.
- Space Complexity: O(n), where n is the length of the string, due to the recursive call stack.

---

## Question 24: Implement a Java function to find the longest common prefix among a list of strings using recursion.

**Topic:** Recursion, String Manipulation

**Difficulty:** Medium

### Problem
Implement a Java function named `findLongestCommonPrefix` that takes an array of strings as input and returns the longest common prefix among them.

### Example
Input: `["flower", "flow", "flight"]`
Expected Output: `"fl"`

### Approach
1. Define a helper method `findLongestCommonPrefixHelper` that takes two strings and the current index.
2. Base case: If the current index is equal to the length of the strings, return the empty string.
3. Recursive case: Call `findLongestCommonPrefixHelper` with the strings from the current index to the end of the array.
4. Compare the characters at the current index of the two strings. If they are the same, continue to the next character. If they are different, return the substring from the start of the current string up to the current index.

### Java Solution
```java
public class LongestCommonPrefixFinder {
    public static String findLongestCommonPrefix(String[] strings) {
        if (strings == null || strings.length == 0) {
            throw new IllegalArgumentException("Array must not be null or empty");
        }
        return findLongestCommonPrefixHelper(strings, 0);
    }

    private static String findLongestCommonPrefixHelper(String[] strings, int index) {
        if (index == strings.length - 1) {
            return "";
        }
        String first = strings[index];
        String second = strings[index + 1];
        return findLongestCommonPrefixHelper(first, second, index);
    }

    private static String findLongestCommonPrefixHelper(String first, String second, int index) {
        if (index == first.length() || index == second.length()) {
            return first.substring(0, index);
        }
        char c1 = first.charAt(index);
        char c2 = second.charAt(index);
        if (c1 == c2) {
            return findLongestCommonPrefixHelper(first, second, index + 1);
        }
        return first.substring(0, index);
    }

    public static void main(String[] args) {
        String[] input = {"flower", "flow", "flight"};
        String result = findLongestCommonPrefix(input);
        System.out.println(result); // Expected output: "fl"
    }
}
```

### Dry Run
1. Initialize `index` to 0, `result` to the empty string.
2. Call `findLongestCommonPrefixHelper` with `first` as `"flower"`, `second` as `"flow"`, and `index` as 0.
   - Since `index` is not equal to the length of the strings, call `findLongestCommonPrefixHelper` with `first` as `"flower"` and `second` as `"flow"` with `index` as 1.
     - Since `index` is not equal to the length of the strings, call `findLongestCommonPrefixHelper` with `first` as `"flower"` and `second` as `"flow"` with `index` as 2.
       - Since `index` is not equal to the length of the strings, call `findLongestCommonPrefixHelper` with `first` as `"flower"` and `second` as `"flow"` with `index` as 3.
         - Since `index` is equal to the length of the strings, return the substring from the start of the current string up to the current index (`"fl"`).
       - Compare the characters at the current index of the two strings. If they are the same, continue to the next character. If they are different, return the substring from the start of the current string up to the current index.
     - Compare the characters at the current index of the two strings. If they are the same, continue to the next character. If they are different, return the substring from the start of the current string up to the current index.
   - Compare the characters at the current index of the two strings. If they are the same, continue to the next character. If they are different, return the substring from the start of the current string up to the current index.
3. Concatenate the result of the recursive call (`fl`) with the current character (`l`).

### Complexity Analysis
- Time Complexity: O(n * m), where n is the number of strings and m is the length of the longest string.
- Space Complexity: O(1), as we are not using any additional space.
