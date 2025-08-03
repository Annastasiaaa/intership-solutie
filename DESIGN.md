# Design Decisions

## Choosing the method for grouping anagrams

We used a Python dictionary (`dict`) in which the key is the word with the letters sorted alphabetically, and the value is a list of all the anagram words corresponding to that key.

- Sorting the letters of a word allows for quick identification of anagrams.
- The code is simple, easy to read and maintain, without the use of external libraries.
---

# Scalability Considerations

## For 10 million words

- The program can work well if it has enough RAM to store all the words and the dictionary.
- Sorting words and inserting them into the dictionary is fast and scalable.
- If there is not enough memory, the file can be processed in chunks. 

## For 100 billion words

- Processing in a single program on a single machine becomes impossible due to memory and time limitations.
- It is recommended to use other technologies.
- The large file is divided into batches, processed in parallel, and the results are combined to obtain the final groups of anagrams.
- Temporary storage of intermediate data can be done in distributed databases or distributed file systems.

