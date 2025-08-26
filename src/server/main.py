from dotenv import load_dotenv
load_dotenv()

from src.server.app import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.server.main:app", host="0.0.0.0", port=8000, reload=True) 