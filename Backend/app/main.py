# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.security import OAuth2PasswordRequestForm

# from .auth import create_token, verify_token
# from .users import verify_user
# from .models import QueryRequest, QueryResponse
# from .schema_fetcher import fetch_schema
# from .prompt_builder import build_prompt
# from .sql_generator import generate_sql_from_llm
# from .sql_executor import execute_sql

# # --------------------- APP INIT ------------------------
# app = FastAPI()

# # --------------------- CORS FIX -------------------------
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],       # Allow ALL origins (localhost:5173)
#     allow_credentials=True,
#     allow_methods=["*"],       # Allow GET, POST, etc.
#     allow_headers=["*"],       # Allow all headers
# )
# # --------------------------------------------------------

# @app.post("/auth/login")
# def login(form: OAuth2PasswordRequestForm = Depends()):
#     user = verify_user(form.username, form.password)
#     if not user:
#         raise HTTPException(status_code=401, detail="Invalid credentials")

#     token = create_token({"sub": user["email"], "name": user["name"]})
#     return {"access_token": token, "token_type": "bearer"}


# @app.post("/api/sql/run", response_model=QueryResponse)
# def run_query(request: QueryRequest, token_data: dict = Depends(verify_token)):

#     schema = fetch_schema()
#     prompt = build_prompt(request.userQuery, schema)

#     sql = generate_sql_from_llm(prompt)
#     data = execute_sql(sql)

#     return QueryResponse(sql=sql, data=data)


from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .users import login_user
from .auth import create_jwt_token, verify_jwt_token
from .models import QueryRequest, QueryResponse
from .schema_fetcher import fetch_schema
from .prompt_builder import build_prompt
from .sql_generator import generate_sql_from_llm
from .sql_executor import execute_sql

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)

@app.post("/auth/login")
async def login(req: Request):
    data = await req.json()

    user = login_user(data["email"], data["password"])

    # FIXED — only email passed
    token = create_jwt_token(user["email"])

    return {"token": token}


@app.post("/api/sql/run", response_model=QueryResponse)
def run_query(request: QueryRequest, user_email: str = Depends(verify_jwt_token)):

    schema = fetch_schema()
    prompt = build_prompt(request.userQuery, schema)

    sql = generate_sql_from_llm(prompt)
    data = execute_sql(sql)

    return QueryResponse(sql=sql, data=data)