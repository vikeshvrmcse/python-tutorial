<!-- @format -->

# 📚 JavaScript Array Methods – Detailed Cheat Sheet
```javascript
This document covers the most commonly used JavaScript array methods with the following details for each:

- ✅ What it does
- 🔢 Parameters
- 🔄 Return value
- 💡 Example
```
---

### 🔹 1. `push()`
```javascript
- ✅ Adds one or more elements to the **end** of an array.
- 🔢 Parameters: `element1, element2, ...`
- 🔄 Returns: The **new length** of the array.


let arr = [1, 2];
let len = arr.push(3, 4);
console.log(arr); // [1, 2, 3, 4]
console.log(len); // 4
```

### 🔹 1. `pop()`
```javascript
✅ Removes the last element of an array.
🔢 Parameters: None
🔄 Returns: The removed element.


let arr = [1, 2, 3];
let removed = arr.pop();
console.log(removed); // 3
console.log(arr); // [1, 2]
```

### 🔹 3. `shift()`
```javascript
✅ Removes the first element of an array.
🔢 Parameters: None
🔄 Returns: The removed element.


let arr = [10, 20, 30];
let item = arr.shift();
console.log(item); // 10
console.log(arr); // [20, 30]
```

### 🔹 4. `unshift()`
```javascript
✅ Adds elements to the start of an array.
🔢 Parameters: element1, element2, ...
🔄 Returns: The new length of the array.


let arr = [2, 3];
let length = arr.unshift(0, 1);
console.log(arr); // [0, 1, 2, 3]
console.log(length); // 4
```

### 🔹 5. `map()`
```javascript
✅ Creates a new array by transforming each element.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: A new array.


let arr = [1, 2, 3];
let squared = arr.map((x) => x * x);
console.log(squared); // [1, 4, 9]
```

### 🔹 6. `filter()`
```javascript
✅ Filters elements based on a condition.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: A new filtered array.


let arr = [1, 2, 3, 4];
let even = arr.filter((x) => x % 2 === 0);
console.log(even); // [2, 4]
```

### 🔹 7. `find()`
```javascript
✅ Returns the first element that matches the condition.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: The first matching element or undefined.


let arr = [5, 10, 15];
let result = arr.find((x) => x > 8);
console.log(result); // 10
```

### 🔹 8. `includes()`
```javascript
✅ Checks if an array contains a value.
🔢 Parameters: searchElement, optional fromIndex
🔄 Returns: true or false.


let arr = ['a', 'b', 'c'];
console.log(arr.includes('b')); // true
```
### 🔹 9. `forEach()`

```javascript
✅ Executes a function on each element (no return).
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: undefined.

let arr = [1, 2, 3];
arr.forEach(x => console.log(x \* 2)); // 2, 4, 6
```
### 🔹 10. `reduce()`
```javascript
✅ Reduces array to a single value.
🔢 Parameters:
callback(accumulator, currentValue, index, array)
initialValue (optional)
🔄 Returns: The final accumulated result.


let arr = [1, 2, 3, 4];
let sum = arr.reduce((total, num) => total + num, 0);
console.log(sum); // 10
```
### 🔹 11. `splice()`

```javascript
✅ Changes contents by removing/replacing/adding elements.
🔢 Parameters: startIndex, deleteCount, item1, item2, ...
🔄 Returns: Array of removed elements.

let arr = ['a', 'b', 'c'];
let removed = arr.splice(1, 1, 'x', 'y');
console.log(arr); // ['a', 'x', 'y', 'c']
console.log(removed); // ['b']
```

### 🔹 12. `slice()`
```javascript
✅ Returns a shallow copy of part of the array.
🔢 Parameters: startIndex, optional endIndex (exclusive)
🔄 Returns: A new array.


let arr = [0, 1, 2, 3];
let sliced = arr.slice(1, 3);
console.log(sliced); // [1, 2]
```

### 🔹 13. `concat()`
```javascript
✅ Merges arrays or values into a new array.
🔢 Parameters: one or more arrays/values
🔄 Returns: A new array.


let arr1 = [1, 2];
let arr2 = [3, 4];
let result = arr1.concat(arr2);
console.log(result); // [1, 2, 3, 4]
```

### 🔹 14. `sort()`
```javascript
✅ Sorts elements (default: as strings).
🔢 Parameters: optional compareFunction(a, b)
🔄 Returns: The sorted array (modifies original).


let arr = [3, 1, 2];
arr.sort((a, b) => a - b);
console.log(arr); // [1, 2, 3]
```
### 🔹 15. `reverse()`

✅ Reverses the order of elements.
🔢 Parameters: None
🔄 Returns: The reversed array (modifies original).

```javascript
let arr = [1, 2, 3];
arr.reverse();
console.log(arr); // [3, 2, 1]
```

### 🔹 16. `indexOf()`

```javascript
✅ Finds the first index at which a given element can be found.
🔢 Parameters: searchElement, fromIndex (optional)
🔄 Returns: The index of the first occurrence, or -1 if not found.

let arr = ['a', 'b', 'c', 'b'];
let index = arr.indexOf('b');
console.log(index); // 1
```

### 🔹 17. `lastIndexOf()`
```javascript
✅ Finds the last index of a given element.
🔢 Parameters: searchElement, fromIndex (optional)
🔄 Returns: The index of the last occurrence, or -1 if not found.

let arr = ['a', 'b', 'c', 'b'];
let index = arr.lastIndexOf('b');
console.log(index); // 3
```

### 🔹 18. `some()`
```javascript
✅ Checks if at least one element passes a test.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: true or false.

let arr = [1, 2, 3, 4];
let hasEven = arr.some(x => x % 2 === 0);
console.log(hasEven); // true
```
### 🔹 19. `every()`
```javascript
✅ Checks if all elements pass a test.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: true or false.

let arr = [2, 4, 6];
let allEven = arr.every(x => x % 2 === 0);
console.log(allEven); // true
```
### 🔹 20. `flat()`
```javascript
✅ Flattens nested arrays into a single-level array.
🔢 Parameters: depth (optional, default is 1)
🔄 Returns: A new flattened array.

let arr = [1, [2, [3, 4]]];
let flatArr = arr.flat(2);
console.log(flatArr); // [1, 2, 3, 4]
```
### 🔹 21. `flatMap()`
```javascript
✅ Maps and then flattens the result by one level.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: A new flattened array.

let arr = [1, 2, 3];
let result = arr.flatMap(x => [x, x * 2]);
console.log(result); // [1, 2, 2, 4, 3, 6]
```
### 🔹 22. `fill()`
```javascript
✅ Fills all or part of an array with a static value.
🔢 Parameters: value, start (optional), end (optional)
🔄 Returns: The modified array (mutates original).

let arr = [1, 2, 3, 4];
arr.fill(0, 1, 3);
console.log(arr); // [1, 0, 0, 4]
```
### 🔹 23. `copyWithin()`
```javascript
✅ Copies part of the array to another location within the same array.
🔢 Parameters: target, start (optional), end (optional)
🔄 Returns: The modified array (mutates original).

let arr = [1, 2, 3, 4, 5];
arr.copyWithin(0, 3);
console.log(arr); // [4, 5, 3, 4, 5]
```
### 🔹 24. `findIndex()`
```javascript
✅ Returns the index of the first element that matches the condition.
🔢 Parameters: callback(currentValue, index, array)
🔄 Returns: Index or -1 if not found.

let arr = [5, 10, 15];
let index = arr.findIndex(x => x > 8);
console.log(index); // 1
```
### 🔹 25. `reduceRight()`
```javascript
✅ Works like reduce(), but processes from right to left.
🔢 Parameters: callback(accumulator, currentValue, index, array), initialValue (optional)
🔄 Returns: The accumulated result.

let arr = ['a', 'b', 'c'];
let result = arr.reduceRight((acc, val) => acc + val);
console.log(result); // "cba"
```
### 🔹 26. `join()`
```javascript
✅ Joins all elements of an array into a string.
🔢 Parameters: separator (optional, default is comma)
🔄 Returns: A string.

let arr = ['apple', 'banana', 'cherry'];
let str = arr.join(' - ');
console.log(str); // "apple - banana - cherry"
```
### 🔹 27. `Array.from()`
```javascript
✅ Creates a new array from an array-like or iterable object.
🔢 Parameters: arrayLike, mapFn (optional)
🔄 Returns: A new array.

let str = 'hello';
let chars = Array.from(str);
console.log(chars); // ['h', 'e', 'l', 'l', 'o']
```
### 🔹 28. `Array.of()`
```javascript
✅ Creates a new array from the given arguments.
🔢 Parameters: element1, element2, ...
🔄 Returns: A new array.

let arr = Array.of(1, 2, 3);
console.log(arr); // [1, 2, 3]
```
### 🔹 29. `Array.isArray()`
```javascript
✅ Checks if the value is an array.
🔢 Parameters: value
🔄 Returns: true or false.

console.log(Array.isArray([1, 2, 3])); // true
console.log(Array.isArray('hello'));  // false
```