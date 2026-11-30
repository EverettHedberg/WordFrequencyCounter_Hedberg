import string
import time

class TextAnalyzer:
    def __init__(self, filename):
        self.filename = filename
        self.text = ""
        self.words = []

    def load_file(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                self.text = file.read()
            return True
        except FileNotFoundError:
            print(f"Could not find '{self.filename}'.")
            return False
        
    def clean_text(self):
        self.words = [word.strip(string.punctuation) for word in self.text.lower().split()
                    if word.strip(string.punctuation)]


class WordFrequencyCounter(TextAnalyzer):
    def __init__(self, filename):
        super().__init__(filename) 
        self.counts = {}

    def count_words(self):
        for word in self.words:
            if word in self.counts:
                self.counts[word] = self.counts[word] + 1
            else:
                self.counts[word] = 1

    def get_top_n(self, n):
        sorted_pairs = sorted(self.counts.items(), key=lambda pair: pair[1], reverse=True)
        return sorted_pairs[:n]

    def display(self, n):
        top_words = self.get_top_n(n)
        print(f"The word with the most frequency is '{top_words[0][0]}', and it was mentioned {top_words[0][1]} times!\n")

        print(f"Top {n} words:")
        for rank, pair in enumerate(top_words, start=1):
            print(f"{rank}. {pair[0]} - {pair[1]}")

    def save_results(self, n, output_filename):
        most_words = self.get_top_n(n)
        with open(output_filename, "w", encoding="utf-8") as f:
            for rank, pair in enumerate(most_words, start=1):
                f.write(f"{rank}. {pair[0]} - {pair[1]}\n")
        
        print(f"Saved to {output_filename}! ")

class FilteredWordCounter(WordFrequencyCounter):
    STOP_WORDS = {"the", "and", "down", "over", "came", "a", "of", "to", "in", "like", "so", "i", "when", "then", "by", "be", "if", "have", "were", "into", "this", "there", "they", "about", "it", "is", "was", "her", "you", "on", "she", "he", "that", "his", "with", "at", "had", "for", "me", "as", "him", "from", "my", "said", "but", "out", "all", "an", "we"}

    def count_words(self):
        for word in self.words:
            if word in self.STOP_WORDS:
                continue
            if word in self.counts:
                self.counts[word] = self.counts[word] + 1
            else:
                self.counts[word] = 1
       
def main():
    filename = input("Please input the file name: ").strip()

    while True:
        try:
            n = int(input("Enter the amount of words youd like to count: "))
            if n > 0:
                break
            print("Enter a positive number.")
        except ValueError:
            print("That is not a number, try again.")

    while True:
        answer = input("Would you like to filter out filler words? Ex: And, it, was, etc. (y/n) ").strip().lower()
        if answer == 'y' or answer == 'n':
            break
        print("Enter (y/n): ")
    if answer == 'y':
        counter = FilteredWordCounter(filename)
    elif answer == 'n':
        counter = WordFrequencyCounter(filename)

    start = time.time()
    if not counter.load_file():
        return
    counter.clean_text()
    counter.count_words()
    end = time.time()

    print(f"Counted {len(counter.words)} words in {end - start:.4f} seconds.\n")
    counter.display(n)

    save_input = input("Would you like to save results to a file? (y/n) ").strip().lower()
    if save_input == 'y':
        output_filename = input("Please enter a file to save to: ").strip()
        counter.save_results(n, output_filename)
        print("Thank you for using the Word counter tool!")
    else:
        print("Save not selected. Thank you for using the Word counter tool!")

if __name__ == "__main__":
    main()