# Intelligent Circular Waste Management

This project is a modular, agent-based Waste Management and Resource Recovery system. It features waste classification, predictive analytics for waste generation, and an interactive frontend.

## Project Structure

- `backend/` - FastAPI backend application containing agents, routes, and main API entrypoint.
- `frontend/` - Streamlit interactive frontend for user interaction and dashboards.
- `database/` - SQLAlchemy models and database configuration.
- `ml/` - Machine learning models for waste segregation and prediction.

## Prerequisites

- Python 3.8 or higher.
- `pip` (Python package installer).

## Installation

1. **Navigate to the project directory** (where this file is located).

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```
   Activate the virtual environment:
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Application

The application consists of a backend API and a frontend UI. You will need to run both simultaneously in separate terminal windows.

### 1. Start the Backend (FastAPI)

Open a terminal, ensure your virtual environment is activated (if you created one), and run the following command from the root project directory:

```bash
uvicorn backend.main:app --reload
```

The backend API will start running at `http://127.0.0.1:8000`. 
You can access the automatic interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

### 2. Start the Frontend (Streamlit)

Open a **new** terminal window, activate your virtual environment, and run the following command from the root project directory:

```bash
streamlit run frontend/app.py
```

The frontend application will automatically open in your default web browser, typically at `http://localhost:8501`.

## Core Features
- **Waste Segregation:** Upload images to classify waste into categories (Recyclable, Organic, Hazardous).
- **Predictive Analytics:** Forecast future waste generation.
- **Incentive System:** Track citizen points for proper waste disposal.
