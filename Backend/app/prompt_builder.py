def build_prompt(query: str, schema: dict) -> str:
    prompt = "You are an SQL generator AI.\n"
    prompt += "You MUST STRICTLY follow the schema.\n"
    prompt += "Rules:\n"
    prompt += "1. Use ONLY the table names and column names from the schema.\n"
    prompt += "2. If the user mentions something not found, choose the closest real column.\n"
    prompt += "3. NEVER invent columns.\n"
    prompt += "4. Return ONLY SQL.\n\n"

    prompt += "Database Schema:\n"
    for table, cols in schema.items():
        prompt += f"- {table} ({', '.join(cols)})\n"

    prompt += "\nUser Query: " + query + "\nSQL:"
    return prompt