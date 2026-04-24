class flashcard:
    def __init__(self, word, meaning):
        self.word=word
        self.meaning=meaning
    
    def __str__(self):

        return self.word+ '('+self.meaning+')'
    
flash=[]
print("Welcome to flashcard application")

while(True):
    word=input("Enter the word you want on your flashcard")
    meaning=input("Enter the definition of the above word")
    
    flash.append(flashcard(word, meaning))
    option = int(input("enter 0, if you want to add another flashcard otherwise enter 1:"))

    if (option):
        break

print("\nYour flashcards")
for i in flash:
    print(">", i)