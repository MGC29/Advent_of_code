# Day 1 - Dusty Shed
 
## Input
 
A plain-text file with one integer ID per line, for example:
 
```
42
7
42
19
7
42
```
 
The list must contain at least 3 distinct IDs, since both parts select the top 3 IDs by frequency.
 
## Part 1: Most common IDs

1. Read the list and store how many times each ID appears.
2. Sort the distinct IDs by their number of occurrences using merge sort. 
3. Take the 3 IDs that appear most often and multiply them together.
 
## Part 2: Least common IDs
Steps 1 and 2 are the same as in Part 1, but for step 3 we take the 3 IDs that appear least often and multiply them together.
