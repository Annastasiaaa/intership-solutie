def group_anagrams(file_name):
    anagrams = {}
    with open(file_name, 'r') as file:
        for line in file:
            word = line.strip()
            if word:
                key = ''.join(sorted(word))
                if key not in anagrams:
                    anagrams[key] = []
                anagrams[key].append(word)
    for group in anagrams.values():
        print(' '.join(group))
group_anagrams("sample.txt")
