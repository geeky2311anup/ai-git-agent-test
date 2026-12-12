## Question 2: Implement a Java function to reverse a given list without using any built-in reverse method.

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

## Question 3: [Question title]

**Topic:** [Java concept]

**Difficulty:** [Easy/Medium/Hard]

### Problem
[Complete problem statement]

### Example
[Input and expected output]

### Approach
[Step-by-step explanation]

### Java Solution
```java
[Complete Java solution]
```

### Dry Run
[Explain the example step by step]

### Complexity Analysis
- Time Complexity: ...
- Space Complexity: ...

Return only the question in Markdown.
