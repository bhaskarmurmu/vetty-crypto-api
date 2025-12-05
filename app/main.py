from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from app.routers import coins, health
from app.auth import create_access_token

description = """
REST API service for cryptocurrency market tracking. 

Features:
- Market data aggregation (INR/CAD pairs)
- Token-based access control
- System health monitoring
"""

app = FastAPI(
    title="Vetty Crypto API",
    description=description,
    version="1.0.0",
    contact={
        "name": "Bhaskar Murmu",
        "email": "murmubhaaskar@gmail.com",
    },
    license_info={
        "name": "MIT",
    },
)

app.include_router(coins.router)
app.include_router(health.router)

@app.post("/token", tags=["Auth"])
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Simulates authentication service - accepts any credentials for testing
    access_token = create_access_token(data={"sub": form_data.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/", include_in_schema=False)
def root():
    return {"message": "Service is running. Documentation available at /docs"}