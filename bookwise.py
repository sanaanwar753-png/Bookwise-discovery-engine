
import re

#BOOK CLASS
class Book:
   
    """
    Stores all metadata for a single book.
    Encapsulation: keeps related data in one place. 
    """
   
    def __init__(self, book_id, title, author, rating, genres, pages, publish_year, price):
        #Store raw values with safe type conversion
        self.book_id = book_id
        self.title = title
        self.author = author
        self.rating = self._safe_float(rating)
        self.genres = self._parse_genres(genres)
        self.pages = self._safe_int(pages)
        self.publish_year = self._extract_year(publish_year)
        self.price = self._safe_float(price)
        
    def _safe_float(self, value):
        """Safely convert to float return 0.0 if invalid."""
        try:
            clean = str(value).strip()
            return float(clean)
        except (ValueError, TypeError):
            return 0.0
        
    def _safe_int(self, value):
        """Safely convert to integer return 0 if invalid."""
        try:
            clean = str(value).strip()
            clean = clean.strip('"').strip("'")  # Remove quotes if present
            return int(clean)
        except (ValueError, TypeError):
            return 0
        
    def _parse_genres(self, text):
        """Convert a string like "[Finction', 'Drama']" to a Pyhton list."""
        if not text or str(text).strip() == '':
            return []
        text = str(text).strip()
        if text.startswith('['):
            text = text[1:]
        if text.endswith(']'):
            text = text[:-1]
        return [genre.strip().strip('"') for genre in text.split(',') if genre.strip()]
        
    def _extract_year(self, value):
        """Extracts a 4-digit year from dates like 09/14/2023."""
        try:
            text = str(value).strip()
            #Look for a 4-digit year first
            match = re.search(r'\b(19\d{2}|20\d{2})\b', text)
            if match:
                return int(match.group(1))
            return 0
        except (ValueError, TypeError):
            return 0
            
    def __repr__(self):
        """Return a string representation of the book."""
        return f"Book({self.book_id}, '{self.title}', '{self.author}', {self.rating}, {self.genres}, {self.pages}, {self.publish_year}, {self.price})"   
    
    
#BOOK COLLECTION CLASS

class BookCollection:
    """
    Stores a collection of Book objects.
    Encapsulation: keeps related data in one place. 
    """
    
    def __init__(self):
        self.books = []
        
    def load_from_csv(self, filename):
        """Load books from a CSV file."""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                
            if len(lines) < 2:
                print("CSV file is empty or has no data rows.")
                return 0
             
            #First line is header  
            headers = lines[0].strip().split(',')
             
            count = 0
            for line in lines[1:]:
                parts = self._split_csv_line(line)
                if len(parts) >= 25:
                    book = Book(
                        book_id=parts[0],
                        title=parts[1],
                        author=parts[3],
                        rating=parts[4],
                        genres=parts[8],
                        pages=parts[12],
                        publish_year=parts[14],
                        price=parts[24]
                    )
                    self.books.append(book)
                    count += 1
            print(f"Successfully loaded {count} books.")
            return count
        except FileNotFoundError:
            print(f"File '{filename}' not found.")
            return 0
        except Exception as e:
            print(f"Error loading books: {e}")
            return 0
    
    def _split_csv_line(self, line):
        """Split a CSV line into parts, handling quoted commas."""
        result = []
        current = ''
        in_quotes = False
        quote_char = None
        
        for char in line:
            if char == '"' and not in_quotes:
                in_quotes = True
                quote_char = '"'
            elif char == '"' and in_quotes:
                in_quotes = False
                quote_char = None
            elif char == ',' and not in_quotes:
                result.append(current.strip())
                current = ''
            else:
                current += char
        if current.strip():
            result.append(current.strip())
        return result
    def get_books(self):
        """Return the list of book objects."""
        return self.books
    def book_count(self):
        """Return the number of books in the collection."""
        return len(self.books)


#SEARCH ENGINE CLASS

class SearchEngine:
    """
    Fast book search and recommendation system.
    Uses indexing and binary search to improve search performance.
    """
    def __init__(self, book_collection):
        self.book_collection = book_collection
        self.books = book_collection.books
        
        #Create a sorted index based on page count for faster similarity searches.
        self.sorted_by_pages = []
        self.build_page_index()
    
    def build_page_index(self):
        """Build a sorted index of books by page count."""
        self.sorted_by_pages = []
        for index, book in enumerate(self.books):
            self.sorted_by_pages.append((book.pages, index))
        
        ##Sort by page number
        self.sorted_by_pages.sort(key=lambda x: x[0])
        print(f"Page index built with {len(self.sorted_by_pages)} entries.")
        
    def _binary_search_find_position(self, target_pages):
        """Binary search to find the position of a book with the given page count."""
        left = 0 
        right = len(self.sorted_by_pages) - 1
        while left <= right:
            mid = (left + right) // 2
            mid_pages = self.sorted_by_pages[mid][0]
            if mid_pages == target_pages:
                return mid #Found exact match
            elif mid_pages < target_pages:
                left = mid + 1
            else:
                right = mid - 1
                
        return left #Return the insertion point if not found
    
    def find_similar_by_pages(self, book_id= None, target_pages=None, top_n=5):
        """Find books with closet page counts using binary search"""
        if book_id is not None:
            #Find the book by ID
            target_book = self._find_book_by_id(book_id)
            if not target_book:
                return []
            target_pages = target_book.pages
            
        if target_pages is None:
            return []
        
        center_position = self._binary_search_find_position(target_pages)
        #Collect closest books around the center position
        
        results = []
        left = center_position - 1
        right = center_position
        
        while len(results) < top_n and (left >= 0 or right < len(self.sorted_by_pages)):
            if left < 0:
                pick_position = right
                right += 1
            elif right >= len(self.sorted_by_pages):
                pick_position = left
                left -= 1
            else:
                left_pages = self.sorted_by_pages[left][0]
                right_pages = self.sorted_by_pages[right][0]
                
                left_diff = abs(left_pages - target_pages)
                right_diff = abs(right_pages - target_pages)
                
                if left_diff <= right_diff:
                    pick_position = left
                    left -= 1
                else:
                    pick_position = right
                    right += 1
            book_index = self.sorted_by_pages[pick_position][1]
            results.append(self.books[book_index])
        return results
    def _find_book_by_id(self, book_id):
        """Find a book in the collection by its ID."""
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None
    
    def filter_books(self, min_rating=0.0, max_pages=99999,
                     min_year=0, max_year=9999, genre=None,
                     author=None, min_price=0.0, max_price=999.99):
        results = []
        scanned = 0
        for book in self.books:
            scanned += 1
            
            if book.rating < min_rating:
                continue
            if book.pages > max_pages:
                continue
            if book.publish_year < min_year or book.publish_year > max_year:
                continue
            if genre and genre not in book.genres:
                continue
            if author and author.lower() not in book.author.lower():
                continue
            if book.price < min_price or book.price > max_price:
                continue
            results.append(book)
        print(f"scanned {scanned} books, found {len(results)} matching criteria.")
        return results, scanned
    
    
#INTERACTIVE MENU

def show_menu():
    print("\n" + "=" * 50)
    print("BookWise Menu:")
    print("=" * 50)
    print("\nPlease choose an option from the menu:\n")
    print(" 1. Search Books by Title")
    print(" 2. Search Books by Author")
    print(" 3. Browse Books by Genre")
    print(" 4. Find Books by page count")
    print(" 5. Filter by Publication Year")
    print(" 6. Filter by Minimum Rating")
    print(" 7. Filter by Price Range")
    print(" 8. Advanced Multi-Criteria Search")
    print(" 9. Find Similar Books")
    print(" 10. Exit program")
    print("\n" + "=" * 50)
    return input("Enter your choice (1-10): ")

    
#MAIN PROGRAM

def main():
    print("=" * 40)
    print("Welcome to BookWise!")
    print("=" * 40)
    
    csv_filename = "books_1.Best_Books_Ever.csv"
    library = BookCollection()
    total = library.load_from_csv(csv_filename)
    
    if total == 0:
        print("No books loaded. Exiting.")
        print(f"csv filename: {csv_filename}")
        return
    print(f"Total books in library: {library.book_count()}")
    
    #Creating a search engine for the loaded books
    search_engine = SearchEngine(library)
    #Search by minimum rating
    print("\n" + "=" * 40)
    print("Books with rating >= 4.5 or higher:")
    results, scanned = search_engine.filter_books(min_rating=4.5)
    
    for i, book in enumerate(results[:5]):
        print(f"{i}. {book.title} - Rating:{book.rating}")
        
    #find similar books by page count
    print("\n" + "=" * 40)
    print("Books around 300 pages:") 
    similar_books = search_engine.find_similar_by_pages(target_pages=300, top_n=5)
    for i, book in enumerate(similar_books):
        print(f"{i}. {book.title} - Pages:{book.pages}")
        
    print("\n program finished successfully.")
    print("=" * 40)
    
if __name__ == "__main__":
    main()
    
    