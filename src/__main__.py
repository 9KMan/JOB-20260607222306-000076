import uvicorn
from src.api.main import app
from src.config import API_PORT

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=API_PORT)
