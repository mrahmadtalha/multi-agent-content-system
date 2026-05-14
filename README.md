# Multi-Agent Content System 🤖

An AI-powered multi-agent system that generates blogs, converts them into structured HTML webpages, and organizes content dynamically based on user-selected topics.

---

## 🚀 Features

- 🧠 AI Writer Agent: Generates structured blog content
- 🎨 Web Designer Agent: Converts content into modern HTML/CSS pages
- 📄 Dynamic file generation based on topic
- 🔗 Modular multi-agent architecture using CrewAI
- ⚡ Powered by Groq LLM (Llama 3)

---

## 🏗️ Workflow

1. User provides a topic (e.g., `"AI trends 2026"`)
2. Writer Agent generates structured blog content in JSON format
3. Web Designer Agent converts the content into a responsive HTML webpage
4. Output is saved as a `.html` file for browser viewing

---

## 🛠️ Tech Stack

- Python
- CrewAI
- Groq API (Llama Models)
- HTML / CSS
- dotenv

---

## 📂 Project Structure

```bash
project/
│
├── agents.py
├── tasks.py
├── main.py
├── pdf_generator.py
├── .env
├── README.md
└── requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## ⚙️ How It Works

### 🧠 Writer Agent
- Researches the provided topic
- Generates structured blog content
- Returns clean JSON output

### 🎨 Web Designer Agent
- Reads structured blog data
- Builds responsive HTML webpage
- Applies clean styling and layout

### 📄 Output
- HTML files generated dynamically
- Easily viewable in any browser
- Optional PDF export support

---

## 📌 Example Topic

```bash
AI Trends 2026
```

Generated Output:
- Blog Content
- HTML Webpage
- Optional PDF File

---

## 📦 Requirements

Example packages used:

```txt
crewai
python-dotenv
groq
```

---

## 🔮 Future Improvements

- Add Streamlit frontend
- Export directly to PDF
- Multi-language support
- AI image generation
- Database integration

---

## 🧪 Example Command

```bash
python main.py
```

Then enter your topic when prompted.

---

## 📤 Push to GitHub

```bash
git add README.md
git commit -m "Add README file"
git push
```

---

## 👨‍💻 Author

**Ahmad Talha**

---
