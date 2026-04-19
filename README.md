# AgroPredict — AI Crop Yield Prediction System

**AgroPredict** is a complete full-stack AI-powered web application that predicts crop yields before planting, empowering Indian farmers with data-driven decisions using Random Forest machine learning.

## ✨ Features

- 🤖 **AI-Powered Predictions**: Random Forest model analyzes soil, weather, and crop data
- 🌾 **10 Major Crops**: Rice, Wheat, Cotton, Sugarcane, Maize, and more
- 📊 **Interactive Dashboard**: Track predictions, view trends, and export data
- 🗺️ **Regional Yield Maps**: Visualize yields across Indian states
- 🔐 **Secure Authentication**: JWT-based user authentication
- 🌍 **Bilingual UI**: English + Telugu translations
- 📱 **Beautiful Dark Theme**: Custom CSS with green agricultural palette
- ⚡ **Real-time Predictions**: Instant yield forecasts with confidence scores

## 🛠️ Tech Stack

### Frontend
- **Streamlit** — Interactive web framework with custom CSS
- **Plotly** — Interactive charts and visualizations
- **Folium** — Interactive maps for regional analysis
- **Pandas** — Data manipulation and export

### Backend
- **FastAPI** — High-performance REST API
- **Motor** — Async MongoDB driver
- **PyJWT** — JWT token management
- **Passlib + Bcrypt** — Password hashing and security

### ML/AI
- **Scikit-learn** — Random Forest Regressor
- **Pandas** — Data processing
- **NumPy** — Numerical computations

### Database & Infrastructure
- **MongoDB** — Document database for users and predictions
- **Docker** — Containerization
- **Docker Compose** — Multi-container orchestration

## 📁 Project Structure

```
agropredict/
├── ml_model/                 # ML Model Service
│   ├── data/
│   │   └── crop_yield_dataset.csv    # 500+ training samples
│   ├── model/                        # Trained models directory
│   ├── generate_dataset.py           # Dataset generator
│   ├── preprocess.py                 # Feature scaling & encoding
│   ├── train.py                      # Model training
│   ├── schema.py                     # Pydantic models
│   ├── app.py                        # FastAPI ML server
│   ├── requirements.txt
│   └── Dockerfile
│
├── backend/                  # FastAPI Backend
│   ├── config.py             # Settings management
│   ├── database.py           # MongoDB connection
│   ├── main.py               # FastAPI app
│   ├── models/               # Pydantic schemas
│   ├── routers/              # API routes (auth, predictions, history)
│   ├── services/             # Business logic
│   ├── middleware/           # JWT authentication
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                 # Streamlit Frontend
│   ├── app.py                # Main entry point
│   ├── pages/                # Multi-page apps
│   │   ├── 1_Landing.py
│   │   ├── 2_Predict.py
│   │   ├── 3_Dashboard.py
│   │   └── 4_Map.py
│   ├── components/           # Reusable UI components
│   ├── utils/                # Helper functions
│   ├── assets/
│   │   └── style.css         # Custom styling
│   ├── requirements.txt
│   └── Dockerfile
│
├── .env                      # Environment variables
├── docker-compose.yml        # Docker orchestration
└── README.md                 # This file
```

## Browser shows `ERR_CONNECTION_REFUSED`

That means **nothing is listening** on the port (usually **8501** for Streamlit). Typical causes:

1. **Servers were never started**, or **stopped** when a terminal or Cursor session closed.  
   **Fix:** use **`START_HERE.bat`** (double‑click in the `agropredict` folder). It opens **three separate windows** — keep them open while you use the app, then open [http://127.0.0.1:8501](http://127.0.0.1:8501).
2. **Streamlit still starting** — wait **15–20 seconds** after the windows appear, then **refresh** the page.
3. **Wrong Python** — run `where python` and install deps with that same interpreter:  
   `pip install -r frontend/requirements.txt` (and backend + ml_model as in Quick Start).

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Python 3.11+ (3.13 supported; use pinned `requirements.txt` wheels)
- MongoDB (or use Docker)
- pip/conda package manager

### Option 1: Run Locally (3 Terminals)

**Terminal 1 - ML Model Service**
```bash
cd ml_model
pip install -r requirements.txt
python generate_dataset.py
python train.py
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Backend API**
```bash
cd backend
pip install -r requirements.txt
cp ../.env .env
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
```

**Terminal 3 - Frontend**
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py --server.port 8501
```

### Option 2: Run with Docker (Recommended)

```bash
docker-compose up --build
```

Wait for all services to start, then access:
- **Frontend**: http://localhost:8501
- **Backend API**: http://localhost:5000/docs
- **ML API**: http://localhost:8000/docs
- **MongoDB**: mongodb://localhost:27017

Compose overrides service discovery for containers: the backend uses `MONGO_URI=mongodb://mongodb:27017` and `ML_API_URL=http://ml_model:8000`; the Streamlit container calls the API at `AGRO_API_URL=http://backend:5000` and `AGRO_ML_URL=http://ml_model:8000`. On your machine you still open http://localhost:8501 in the browser.

## 📊 API Endpoints

### Authentication
```
POST   /api/auth/signup      Create new account
POST   /api/auth/login       Login and get JWT token
GET    /api/auth/me          Get current user profile
```

### Predictions
```
POST   /api/predictions/predict     Make a yield prediction
GET    /api/predictions/history     Get user's prediction history
GET    /api/predictions/:id         Get specific prediction
DELETE /api/predictions/:id         Delete a prediction
```

### Analytics
```
GET    /api/history/stats    Get user statistics and trends
```

### ML Model
```
POST   /predict              Predict crop yield (internal)
GET    /crops                List available crops
GET    /soils                List available soils
GET    /health               ML service status
```

## 🧠 ML Model Details

### Algorithm
- **Random Forest Regressor** with 200 trees
- **Features**: 10 inputs (crop type, soil type, weather, nutrients, season, area)
- **Target**: Yield tons/hectare

### Performance
- Metrics depend on the synthetic dataset; after training, check the `train.py` console output for R², MAE, RMSE, and CV scores.
- Typical range on this generated data: R² above 0.95 with MAE varying by crop scale (e.g. sugarcane uses much larger tonnage than cereals).

### Training Data
- **Samples**: 500 realistic rows
- **Crops**: 10 major Indian crops
- **Soils**: 7 soil types
- **Seasons**: Kharif, Rabi, Zaid
- **Realistic Correlations**: Based on agricultural domain knowledge

## 🔐 Security

- **Password Hashing**: Bcrypt with 12 rounds
- **JWT Tokens**: 7-day expiration by default
- **CORS**: Configured for frontend access
- **Input Validation**: Pydantic models for all API inputs
- **Protected Routes**: All prediction/history endpoints require authentication

## 🌍 Internationalization

- **English** (en) - Default
- **Telugu** (te) - Indian regional language

Switch languages using the selector in the navbar.

## 📈 Features Roadmap

- [ ] Multi-language support (Hindi, Kannada, Tamil)
- [ ] Mobile app (React Native)
- [ ] Soil moisture sensor integration
- [ ] Weather API integration for real-time data
- [ ] Community marketplace for crop exchange
- [ ] Government subsidy eligibility checker
- [ ] SMS/WhatsApp notifications
- [ ] Offline prediction capability

## 🤝 Contributing

Contributions welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

MIT License - See LICENSE file for details

## 👥 Team

Developed with ❤️ for Indian farmers

## 📞 Contact & Support

- **Email**: support@agropredict.com
- **Phone**: +91-9876543210
- **Website**: www.agropredict.com
- **GitHub Issues**: [Report bugs here](https://github.com/agropredict/issues)

## 🙏 Acknowledgments

- Indian Agricultural Research Institute (IARI) for crop data
- Streamlit team for the amazing framework
- FastAPI community for the robust API framework
- All our farmer friends for valuable feedback

---

**Built with Python | Powered by AI | For Every Farm**

🌱 Let's make farming smarter! 🌱
