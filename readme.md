

# ✨ Insight Engine: A Keyword Extraction Tool

A professional, full-featured web application built with **Flask** and **spaCy**. This tool allows users to extract keywords from text, view a comprehensive analysis, and interact with the results through a clean, modern, and responsive user interface.

## About The Project

This application provides a complete solution for text analysis. Users can paste in any block of text and receive an instant breakdown of the most important keywords. The results are presented in two ways: a high-level view of the **top keywords** and a detailed, **searchable table of all keywords** found, complete with frequency counts.

Interactive features like **text-to-speech** on keyword badges and a **multi-format copy dropdown** make this a powerful and user-friendly tool for students, writers, and analysts.

The backend is built with the lightweight Flask web framework, while the core Natural Language Processing (NLP) logic is handled by spaCy, a state-of-the-art library for NLP in Python.

-----

## Screenshots

\<table\>
\<tr\>
\<td\>\<img src="assets/image1.png" alt="Screenshot of the input form" width="400"\>\</td\>
\<td\>\<img src="assets/image2.png" alt="Screenshot of the results table" width="400"\>\</td\>
\</tr\>
\</table\>

-----

## 🚀 Features

  * **Top N Keyword Display**: Shows the most frequent keywords as interactive badges.
  * **Interactive Badges**: Click any keyword badge to hear it spoken aloud using text-to-speech.
  * **Multi-Format Copying**: Copy the top keywords formatted with commas, hashtags, or spaces.
  * **Complete Keyword Analysis**: View a detailed table of every unique keyword found and its frequency.
  * **Live Search Filter**: Instantly search and filter the complete keyword list in real-time.
  * **Responsive UI**: A professional and clean interface that works perfectly on desktop and mobile devices.

-----

## 🔧 Technologies Used

  * **Backend**: Python, Flask, spaCy
  * **Frontend**: HTML, CSS, Bootstrap 5, Font Awesome

-----

## Getting Started

Follow these instructions to get the project running on your local machine.

### ⚙️ Installation & Setup

1.  **Project Folder**
    Ensure all your files (`app.py`, `templates/index.html`) are in a dedicated project folder.

2.  **Create `requirements.txt`**
    Create a file named `requirements.txt` in your project folder and add:

    ```
    Flask
    spacy
    ```

3.  **Create and Activate Virtual Environment**

    ```bash
    # Create the venv
    python -m venv venv

    # Activate on Windows
    .\venv\Scripts\activate

    # Activate on macOS/Linux
    source venv/bin/activate
    ```

4.  **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

5.  **Download spaCy Language Model**

    ```bash
    python -m spacy download en_core_web_sm
    ```

-----

### ▶️ How to Run the Application

1.  Make sure your virtual environment is active.
2.  Run the Flask server from your terminal:
    ```bash
    flask run
    ```
3.  Open your web browser and go to: **`http://127.0.0.1:5000`**