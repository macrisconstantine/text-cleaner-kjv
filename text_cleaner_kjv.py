import re
import cloudscraper
from bs4 import BeautifulSoup
import time
import os

urls = [
    # Paste your own list of URLs here
    # The ones used for this script initially were the books of the old testament from Genesis to Daniel in KJV

    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1477',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=220736',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=407964',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=547346',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=741530',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=902208',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1012257',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1120102',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1134457',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1275889',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1392613',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1531400',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1662819',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1787641',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1939275',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=1983856',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2046938',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2079883',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2190116',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2453471',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2546945',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2578814',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2594466',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=2808522',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=3052580',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=3072952',
    # 'https://quod.lib.umich.edu/cgi/k/kjv/kjv-idx?type=DIV1&byte=3297390'
]

# The whole list of books/chapters/texts to be merged/cleaned should be titled here in order in this list
books = ['genesis', 'exodus', 'leviticus', 'numbers', 'deuteronomy', 
    'joshua', 'judges', 'ruth', '1 samuel', '2 samuel', 
    '1 kings', '2 kings', '1 chronicles', '2 chronicles', 
    'ezra', 'nehemiah', 'esther', 'job', 'psalms', 
    'proverbs', 'ecclesiastes', 'song of solomon', 'isaiah', 
    'jeremiah', 'lamentations', 'ezekiel', 'daniel', 'hosea', 
    'joel', 'amos', 'obadiah', 'jonah', 'micah', 'nahum', 
    'habakkuk', 'zephaniah', 'haggai', 'zechariah', 'malachi']

# Create a scraper instance
scraper = cloudscraper.create_scraper() 

# Define the regex pattern(s) you would like cleaned/replaced
bracket_num_pattern = r'\[\d+\]'

# Main function for scraping the pages for text and cleaning/saving the result
def save_books():
    # Loop through URLs with an incrementing index as well
    for i, url in enumerate(urls):
        try:
            # Simply output user feedback to show why there is a pause before scraping each page
            print(f"Bypassing protection for {books[i]}...")
            
            # Use scraper instead of requests
            response = scraper.get(url)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Target the specifically targetted text area to avoid junk
            # On this site, the text is usually inside a <div id="maincontent">
            content = soup.find('div', id='maincontent')
            raw_text = content.get_text() if content else soup.get_text()

            # Name the book in order according to the list
            book_name = books[i]

            # Name and save the cleaned text (this can be run independently of the second function if the user
            # wants the files to be saved individually)
            output_filename = book_name + '_cleaned.txt'
            
            # Open the file and clean/replaced the desired regex patterns in the text line by line
            with open(output_filename, 'w', encoding='utf-8') as outfile:
                for line in raw_text.splitlines():
                    # Apply your regex
                    line = re.sub(bracket_num_pattern, '', line)
                    cleaned_line = re.sub(r'\s+', ' ', line).strip()
                    # Add the line to the file
                    if cleaned_line:
                        outfile.write(cleaned_line + '\n')
            #
            print(f"Done: {output_filename}")
            
            # Be nice to the server so they don't hard-block your IP
            time.sleep(3)

        except Exception as e:
            print(f"Error on {books[i]}: {e}")
    print("\nProcess finished.")

def combine_books():
        
    # Configuration
    input_dir = 'cleaned_kjv_ot_books'
    junk_string = "Bible, King James Version"
    output_filename = "KJV_Old_Testament.txt"
    try:
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            for book in books:
                # Look for the file matching the book name
                filename = f"{book}_cleaned.txt"
                file_path = os.path.join(input_dir, filename)
                
                if os.path.exists(file_path):
                    print(f"Adding {book.capitalize()}...")
                    
                    # Optional: Add a clear header for the start of the book
                    outfile.write(f"--- BOOK OF {book.upper()} ---\n\n")
                    
                    with open(file_path, 'r', encoding='utf-8') as infile:
                        for line in infile:
                            # Remove the junk string
                            clean_line = line.replace(junk_string, "").strip()
                            
                            if clean_line:
                                outfile.write(clean_line + '\n')
                    
                    # Add spacing after the book ends
                    outfile.write('\n\n')
                else:
                    print(f"Warning: Could not find file for {book} at {file_path}")

        print(f"\nSuccess! Biblical order merge complete: {output_filename}")

    except Exception as e:
        print(f"An error occurred: {e}")

# save_books()
# combine_books()
