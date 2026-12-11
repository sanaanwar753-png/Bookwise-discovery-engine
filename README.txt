BookWise 
FdSc Software Development

Project Description:
BookWise is a Python book search and recommendation engine. This 
program reads book data from CSV file, stores each book as an object, and provides two.
main features:
1. Multi-condition filtering (ratings, pages, year, genre, author, and price).
2. Fast similarity search to find books with a similar number of pages using binary search.

The main requirment was to build the CSV parser manaually, without using Python's build in
csv library.

Files Included:
1. bookwise.py: the complete main Python program.
2. books_1.Best_Books_Ever.csv: the source book dataset.
3. README.txt: The file.

How to Run:
1. Make sure bookwise.py and the CSV file are in the same folder.
2. Open VS Code or terminal.
3. Run the command:
python bookwise.py

Key Programming Features:
1. Object-Oriented Programming: Book, BookCollection, SearchEngine classes.
2. Custom manaual CSV parser to handle commas inside quotation marks.
3. Linera search for flexible multi-criteria filtering.
4. Binary search for fast similarity recommendation.
5. Error handling: Missing file detection and skipping incomplete CSV rows.
6. Data validation: Safe conversion of raw string data into numbers.

Known Limitations:
1. The interactive menu is patially implemented.
2. Similarity recommendations currently only use page count, not genre or rating.
3. Some incomplete CSV rows are skipped during loading.

Future Improvements:
1. Fully complete the interactive user menu.
2. Build pre-made indexes to speed up filtering.
3. Create multi-factor recommendations using genre, rating and author. 