import random
import time

class AI_Poem_Generator:
    def __init__(self):
        self.nouns = ["moon", "stars", "ocean", "mountains", "forest"]
        self.adjectives = ["beautiful", "gorgeous", "stunning", "amazing", "breathtaking"]
        self.verbs = ["shines", "twinkles", "sparkles", "dances", "sings"]
        self.prepositions = ["in", "on", "at", "with", "from"]

    def generate_poem(self):
        poem = []
        for i in range(4):
            line = []
            word_count = random.randint(5, 15)
            for j in range(word_count):
                if j == 0:
                    line.append(random.choice(self.nouns))
                elif j == 1:
                    line.append(random.choice(self.adjectives))
                elif j == 2:
                    line.append(random.choice(self.verbs))
                else:
                    line.append(random.choice(self.prepositions))
            poem.append(" ".join(line))
        return "\n".join(poem)

    def generate_long_poem(self):
        long_poem = []
        for i in range(10):
            long_poem.append(self.generate_poem())
        return "\n\n".join(long_poem)

def main():
    generator = AI_Poem_Generator()
    print(generator.generate_long_poem())
    time.sleep(2)
    print("Poem generation complete")

if __name__ == "__main__":
    main()