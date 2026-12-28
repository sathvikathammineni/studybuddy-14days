# Day 8 - Document Loading and Summarisation

## What I Learned

- Learned how to load PDF files using PyPDFLoader.
- Learned how to load web pages using WebBaseLoader.
- Learned how to load text files using TextLoader.
- Printed the number of documents and their metadata.
- Used the Stuff method to summarise a web page.
- Used the Map-Reduce method to summarise a PDF.

## Stuff vs Map-Reduce

### Stuff Method
- Combines the document content into one prompt.
- Faster for short documents.
- Used for summarising the web page.

### Map-Reduce Method
- Summarises each page separately.
- Combines the page summaries into one final summary.
- Useful for longer documents.

## Comparison

- More complete summary: Map-Reduce, because it processes each PDF page separately.
- Faster method: Stuff, because it uses one prompt for the web page.

## Result

Successfully loaded PDF, web page and text documents and generated summaries using both methods.