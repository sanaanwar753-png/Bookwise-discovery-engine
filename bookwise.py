#BOOK CLASS

from fileinput import filename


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
            return float(value)
        except (ValueError, TypeError):
            return 0.0
        
    def _safe_int(self, value):
        """Safely convert to integer return 0 if invalid."""
        try:
            clean = str(value).strip()
            return int(clean) if clean.isdigit() else 0
        except (ValueError, TypeError):
            return 0
        
    def _parse_genres(self, text):
        """Convert CSV string like "[Finction', 'Drama']" to a Pyhton list."""
        if not text or str(text).strip() == '':
            return []
        #Remove brackets and quotes, then split by comma
        text = str(text).strip().strip('[]"\'')
        return [genre.strip().strip('"\'' ) for genre in text.split(',') if genre.strip()]
        
    def _extract_year(self, value):
        """Extracts a 4-digit year from a string, returns 0 if not found."""
        try:
            text = str(value).strip()
            #Search for a 4-digit year
            digits = ''.join(ch for ch in text if ch.isdigit())
            if len(digits) >= 4:
               year = int(digits[:4])
               return year if 1000 <= year <= 9999 else 0
            return 0
        except (ValueError, TypeError):
            return 0
            
    def __repr__(self):
        """Return a string representation of the book."""
        return f"Book({self.book_id}, '{self.title}', '{self.author}', {self.rating}, {self.genres}, {self.pages}, {self.publish_year}, {self.price})"   
    
    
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
                if len(parts) >= 8:
                    book = Book(
                        book_id=parts[0],
                        title=parts[1],
                        author=parts[2],
                        rating=parts[3],
                        genres=parts[4],
                        pages=parts[5],
                        publish_year=parts[6],
                        price=parts[7]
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
            if char in('"', "'") and not in_quotes:
                in_quotes = True
                quote_char = char
            elif char == quote_char and in_quotes:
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
        """Return the list of books."""
        return len(self.books)
    
    
class SearchEngine:
    """
    Fast book search and recommendation system.
    Uses indexing and binary search to improve search performance.
    """
    def __init__(self, book_collection):
        self.book_collection = book_collection
        self.booka = book_collection.books
        
        #Create a sorted index based on page count for faster similarity searches.
        self.sorted_by_pages = []
        self.build_page_index()
    def build_page_index(self):
        """Build a sorted index of books by page count."""
        self.sorted_by_pages = []
        for idx, book in enumerate(self.booka):
            self.sorted_by_pages.append((book.pages, index))
    
    