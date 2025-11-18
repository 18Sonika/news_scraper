# 📰 News Headlines Scraper

A simple Python-based **web scraper** that automatically collects the **latest news headlines** from a public news website using `requests` and `BeautifulSoup`.  
The scraped headlines are stored in a text file (`headlines.txt`) for offline use and data analysis.

---

## 🚀 Features
- Fetches live news headlines from a real website  
- Uses web scraping techniques with BeautifulSoup  
- Automatically saves all extracted headlines into a `.txt` file  
- Lightweight, fast, and beginner-friendly  
- Demonstrates Python web scraping workflow  

---

## 🛠️ Technologies Used
- **Python 3**
- **Requests** library
- **BeautifulSoup (bs4)** for HTML parsing

Install dependencies:

```bash
pip install requests beautifulsoup4

▶️ How to Run the Project

Clone the repository:

git clone https://github.com/18Sonika/news_scraper.git
Navigate to the project folder:

cd news_scraper


Install required modules:

pip install requests beautifulsoup4


Run the scraper:

python news_scraper.py


View scraped headlines in:

headlines.txt

🧠 How It Works

The script sends a GET request to a news website using requests.

BeautifulSoup parses the HTML and searches for headline tags (<h2>).

Headlines are cleaned and extracted as text.

All headlines are written to headlines.txt.

