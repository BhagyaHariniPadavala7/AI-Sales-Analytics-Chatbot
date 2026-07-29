import pandas as pd
import requests
from tabulate import tabulate
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_1 = "llama3"
MODEL_2 = "deepseek-r1"

df = pd.read_csv("sales.csv")
df['order_date'] = pd.to_datetime(df['order_date'])

print("Dataset loaded:", df.shape)
print("Columns:", df.columns.tolist())


def ask_llm(model, prompt):
    try:
        response = requests.post(
            OLLAMA_URL,
            json={"model": model, "prompt": prompt, "stream": False}
        )
        return response.json().get("response", "")
    except:
        return ""


def clean_query(text):
    text = re.sub(r"```python|```", "", text)
    text = text.replace("`", "").strip()
    if text.startswith("print("):
        text = text[6:-1]
    return text.strip()


def detect_invalid_fields(question):
    question = question.lower()
    invalid_fields = ["region", "country", "city"]
    for field in invalid_fields:
        if field in question:
            return field
    return None


def fallback_query(user_query):
    q = user_query.lower()

    if "top" in q and "product" in q and "revenue" in q:
        return "df.groupby('product_id')['revenue'].sum().nlargest(5)"

    if "total profit" in q:
        return "df['profit'].sum()"

    if "total revenue" in q:
        return "df['revenue'].sum()"

    if "average discount" in q:
        return "df['discount'].mean()"

    if "number of orders" in q or "how many orders" in q:
        return "len(df)"

    if "2023" in q and "profit" in q:
        return "df[df['order_date'].dt.year == 2023]['profit'].sum()"

    if "2024" in q and "revenue" in q:
        return "df[df['order_date'].dt.year == 2024]['revenue'].sum()"

    return None


def generate_query(user_query):
    prompt = f"""
You are a pandas expert.

STEP 1: Extract parameters from the user query.
STEP 2: Convert into a SINGLE-LINE pandas expression.

STRICT RULES:
- Use ONLY dataframe 'df'
- DO NOT use print()
- DO NOT assign variables
- Output ONLY ONE LINE

Columns: {df.columns.tolist()}

Question: {user_query}
"""
    q1 = ask_llm(MODEL_1, prompt)
    q2 = ask_llm(MODEL_2, prompt)
    return q1, q2


def select_best_query(q1, q2):
    q1 = clean_query(q1)
    q2 = clean_query(q2)

    print("\nLLM Query Comparison:")
    print("Model 1:", q1)
    print("Model 2:", q2)

    if q1 == q2:
        print("Both models generated similar queries.")
    else:
        print("Models generated different queries.")

    for q in [q2, q1]:
        if not q or "df" not in q:
            continue
        try:
            result = eval(q, {"__builtins__": {}}, {"df": df, "pd": pd})
            if hasattr(result, "__len__"):
                if len(result) == 0:
                    continue
                if len(result) > 10:
                    print("Too many results (>10)")
            return q
        except:
            continue

    return ""


def run_query(query):
    try:
        result = eval(query, {"__builtins__": {}}, {"df": df, "pd": pd})

        if isinstance(result, pd.Series):
            result = result.reset_index()
            result.columns = ["Column", "Value"]

        elif not isinstance(result, pd.DataFrame):
            result = pd.DataFrame({"Result": [result]})

        return result

    except Exception as e:
        print("Query error:", e)
        return None


def summarize_results(data):
    prompt = f"""
Summarize this sales dataset result:

{data.to_string()}

Give 2-3 key insights.
"""
    s1 = ask_llm(MODEL_1, prompt)
    s2 = ask_llm(MODEL_2, prompt)
    return s1, s2


def resolve_conflict(s1, s2, data):
    prompt = f"""
Compare these summaries:

Summary 1:
{s1}

Summary 2:
{s2}

Data:
{data.to_string()}

If different, resolve and mention discrepancy.
Otherwise give final summary.
"""
    return ask_llm(MODEL_1, prompt)


def chatbot():
    print("\nSALES DATASET CHATBOT\n")

    print("This dataset contains e-commerce sales transactions including orders, products, customers, revenue, cost, profit, and discounts.")

    print("\nExample questions:")
    print("• What are the top 5 products by revenue?")
    print("• What is the total profit in 2023?")
    print("• Who are the top customers by profit?")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        invalid = detect_invalid_fields(question)
        if invalid:
            print(f"Invalid field: '{invalid}' not in dataset.")
            print("Available columns:", df.columns.tolist())
            continue

        fallback = fallback_query(question)

        if fallback:
            
            query = fallback
        else:
            q1, q2 = generate_query(question)
            query = select_best_query(q1, q2)

        print("\nSelected Query:\n", query)

        if not query:
            print("Could not generate valid query.")
            continue

        result = run_query(query)

        if result is None:
            print("Query failed.")
            continue

        if hasattr(result, "__len__"):
            if len(result) == 0:
                print("No data found.")
                continue
            if len(result) > 10:
                print("Too many results. Refine your query.")
                continue

        print("\nRaw Data:\n")
        print(tabulate(result, headers="keys", tablefmt="grid"))

        s1, s2 = summarize_results(result)

        print("\nModel 1 Summary:\n", s1)
        print("\nModel 2 Summary:\n", s2)

        if s1 != s2:
            print("\nDiscrepancy detected.")

        final = resolve_conflict(s1, s2, result)

        print("\nFinal Summary:\n", final)


if __name__ == "__main__":
    chatbot()