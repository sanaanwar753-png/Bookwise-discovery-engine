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
        self.pages = self._safeint(pages)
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
                
                
                