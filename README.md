# google-link-scraper
Script that uses google custom search engine and google api to compile a csv file of first 30 pages to pop up. 

Particularly useful for searching for graduate roles. Attached is an example csv for the search query 'Graduate Data Scientist Programme 2026' .

### Requirements

- from googleapiclient.discovery import build
- Personal Google Cloud API Key from https://developers.google.com/custom-search/v1/overview
- Custom Search Engine ID from https://cse.google.com/cse/all

### Prompt used to create script:

Design a prompt to produce a script that performs a search on google for keywords 
(graduate, role title, location) and puts the first 30 listings into a csv file with 
company name, url and role title:
- the script should use google custom search api and custom search engine
