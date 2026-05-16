#Word frequency Counter
def word_freq_counter(text):

    word_freq = {}
    words = text.split()
    
    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
    return word_freq

print(word_freq_counter("the cat and the dog and the bird"))
print(word_freq_counter("apple banana apple cherry banana"))
print(word_freq_counter("Hello world Hello"))
print(word_freq_counter("one"))

