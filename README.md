# 🍲 AI Recipe Recommender

An AI-powered Recipe Recommendation System built using **Python**, **LangChain**, and **Google Gemini API**. This application suggests recipes based on the ingredients provided by the user and remembers previous conversations using LangChain message history.

---

## 📌 Features

- Suggests recipes based on available ingredients
- Uses PromptTemplate for structured prompts
- Uses LangChain LCEL Chain
- Uses Google Gemini AI for recipe generation
- Remembers previous conversations using RunnableWithMessageHistory
- Handles API errors using try-except
- Stores API key securely using `.env`

---

## 🛠️ Technologies Used

- Python
- LangChain
- Google Gemini API
- python-dotenv

---

## 📂 Project Structure

```
AI-Recipe-Recommender/
│── recipe_recommender.py
│── README.md
│── .gitignore
│── requirements.txt
│── .env (Not uploaded to GitHub)
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/monikaanbazhagan/AI-Recipe-Recommender.git
```

Move into the project folder

```bash
cd AI-Recipe-Recommender
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## 🔑 Create a .env File

Create a file named `.env` inside the project folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the Project

```bash
python recipe_recommender.py
```

---

## 💬 Example

### User

```
I have chicken and rice
```

### AI

```
Recipe 1: Chicken Fried Rice

Recipe 2: Garlic Chicken Rice Bowl
```

### User

```
Now suggest something with vegetables
```

### AI

```
Vegetable Stir Fry

Mixed Vegetable Soup
```

The assistant remembers the previous conversation using LangChain Message History.

---

## 🔄 Project Workflow

```
User Input
      │
      ▼
PromptTemplate
      │
      ▼
LCEL Chain
      │
      ▼
Google Gemini AI
      │
      ▼
Recipe Suggestion
      │
      ▼
Message History
```

---

## 🔒 Security

- API Key is stored in `.env`
- `.env` is ignored using `.gitignore`
- API key is never uploaded to GitHub

---

## 👩‍💻 Author

**Monikaanbazhagan**

AI Recipe Recommender Project using LangChain and Google Gemini API.

