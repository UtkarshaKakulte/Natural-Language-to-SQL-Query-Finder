# 🔍 Natural Language to SQL Query Finder

A simple Streamlit app that converts plain English instructions into corresponding SQL queries using a pre-generated CSV containing 1000+ examples.

> Built to help beginners and developers quickly reference SQL syntax using natural language.

---

## 🚀 Features

- ✅ Converts English instructions into SQL
- 🔍 Fuzzy matching using `difflib`
- 📂 Backed by `sql_queries.csv` with 1000+ entries
- 🌐 Web interface using Streamlit

---

## 📸 Demo

![screenshot](https://user-images.githubusercontent.com/your-screenshot.png)  
*Type “create a table” → Get “CREATE TABLE table_name (...);” instantly!*

---

## 🛠️ Installation

### 1. Clone the Repo

```bash
git clone https://github.com/UtkarshaKakulte/sql-query-finder.git
cd sql-query-finder
````

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

> Requirements:

```txt
streamlit
pandas
```

### 3. Run the App

```bash
streamlit run app.py
```

---

## 📁 File Structure

```
📦 sql-query-finder/
├── app.py                  # Streamlit application
├── sql_queries.csv         # Contains natural language + SQL pairs
├── README.md               # You're here!
├── requirements.txt        # Dependencies
```

---

## 📚 Example Instructions

| Instruction        | SQL Output                                                        |
| ------------------ | ----------------------------------------------------------------- |
| create a table     | CREATE TABLE table\_name (id INT, name VARCHAR(100));             |
| insert into table  | INSERT INTO table\_name (id, name) VALUES (1, 'Alice');           |
| select all records | SELECT \* FROM table\_name;                                       |
| drop a database    | DROP DATABASE my\_database;                                       |
| inner join tables  | SELECT \* FROM table1 INNER JOIN table2 ON table1.id = table2.id; |

---

## 💡 Future Ideas

* [ ] Add SQLite execution support
* [ ] Search by keywords or tags
* [ ] Use semantic search (e.g., Sentence Transformers)
* [ ] Dark mode and UI enhancements

---

## 🙌 Acknowledgments

Created by [@UtkarshaKakulte](https://github.com/UtkarshaKakulte)
With inspiration from SQL learners and dev tools.

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
