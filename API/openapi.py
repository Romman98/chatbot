from openai import OpenAI


client = OpenAI()

def generate_answer(question, result):
    prompt = f"""
    You are an assistant.
    Convert this database result into a human-readable English sentence.

    Question: {question}
    Result: {result}

    Answer in simple English.
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    output = response.choices[0].message.content.strip()
    print(output)
    return output

def generate_sql(question):
    prompt = f"""
    You are a SQL generator.

    Rules:
    - ONLY return a valid SELECT MySQL query
    - Make sure to use aliases for table names
    - NO explanations
    - NO quotes
    - NO markdown (no ```)

    Database schema:
    customers(CustomerID, CustomerName, Segment)
    orders(OrderID, CustomerID, ProductID, price)
    products(ProductID, Category, Subcategory, ProductName)
    shipment(OrderID, OrderDate, ShipDate, ShipMode, CustomerID, Country, City, State, PostalCode, Region, TotalPrice)

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    sql = response.choices[0].message.content.strip()

    # 🔥 CLEAN OUTPUT
    sql = sql.replace("```sql", "").replace("```", "").strip()
    sql = sql.strip('"').strip("'")

    return sql