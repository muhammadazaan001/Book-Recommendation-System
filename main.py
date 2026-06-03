import random

books = {
    "fantasy": ["Harry Potter", "The Lion, the Witch, and the Wardrobe", "The Fifth Season", "A Court of Thorns and Roses"],
    "science fiction": ["Dune by Frank Herbert", "Foundation by Isaac Asimov", "The Martian by Andy Weir", "Neuromancer by William Gibson"],
    "horror": ["Dracula", "Horror Book 1", "Horror Book 3"]
}

genre = input("Enter the genre (Fantasy, Science Fiction, Horror): ").lower()

if genre in books:
    print("📚 Recommended Book:", random.choice(books[genre]))
else:
    print("❌ Genre not found.")




