# 📺 YouTube Comment Scraper (Excel Exporter)

This tool extracts comments from any YouTube video within the limits you specify using the YouTube Data API v3 and converts them into an analyzable Excel (`.xlsx`) file.

---

## ✨ Featured Features

- Automatic URL Analysis: Automatically extracts the Video ID from standard or shortened YouTube links.

- Flexible Limits: You specify how many comments you want to extract.

Example: 100, 1000, 10000+

- Rich Dataset:

Exports the following information:

- Author name

- - Comment text

- Number of likes

- Publication date

- * Progress Tracking: You can see how much of the process is completed in real-time via the terminal using the `tqdm` library.

---

## 🛠️ Installation and Preparation

### 1) Clone the repository

```bash

git clone https://github.com/mertyigitdagli/youtube-comment-scraper.git

cd youtube-comment-scraper

### 2) Install the necessary libraries

```bash
pip install -r requirements.txt

### 3) Obtain the YouTube API key

* Go to Google Cloud Console.

* Create a new project.

* Enable the YouTube Data API v3 service.

Create a new API Key from the Credentials tab.

### 🚀 Usage

When you run the script, you will be asked for the following information in order:

Video URL

Your API key

Number of comments to retrieve

To run:

python main.py

### 📦 Dependencies

This project uses the following Python libraries:

google-api-python-client

pandas

tqdm

openpyxl

### 📌 Requirements

Python 3.8+

Internet connection

A valid YouTube Data API v3 key
