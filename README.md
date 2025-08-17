<div align="center">

# 🏥 FastAPI Patient Management System
</div>
<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)

*A modern, fast, and feature-rich Patient Management API built with FastAPI*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1-green.svg)](https://fastapi.tiangolo.com)

</div>

---

## 🌟 Features

### 🎯 Core Functionality
- **📝 Complete CRUD Operations** - Create, Read, Update, Delete patients
- **🧮 Automatic BMI Calculation** - Real-time BMI computation with health verdicts
- **🔍 Advanced Filtering** - Sort patients by height, weight, or BMI
- **📊 Health Analytics** - Automatic health categorization (Underweight, Normal, Overweight, Obesity)
- **🛡️ Data Validation** - Robust input validation using Pydantic models

### 🔧 Technical Features
- **⚡ High Performance** - Built with FastAPI for maximum speed
- **📋 Interactive API Documentation** - Auto-generated Swagger UI and ReDoc
- **🔒 Type Safety** - Full type hints and validation
- **🎨 Clean Architecture** - Well-structured code with separation of concerns

---

## 🚀 Quick Start

### Prerequisites
- 🐍 Python 3.10+
- 📦 pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd FastAPI
   ```

2. **Create and activate virtual environment**
   ```bash
   # Create virtual environment
   python -m venv FastAPI
   
   # Activate virtual environment
   # On Windows:
   FastAPI\Scripts\activate
   # On macOS/Linux:
   source FastAPI/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install fastapi uvicorn pydantic
   ```

4. **Run the application**
   ```bash
   uvicorn main:app --reload
   ```

🎉 **That's it!** Your API is now running at `http://localhost:8000`

---

## 📖 API Documentation

### 🌐 Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 📋 API Endpoints

| Method | Endpoint | Description | Status |
|--------|----------|-------------|---------|
| `GET` | `/` | Welcome message | ✅ |
| `GET` | `/view` | Get all patients | ✅ |
| `GET` | `/patient/{patient_id}` | Get specific patient | ✅ |
| `GET` | `/sort` | Sort patients by criteria | ✅ |
| `POST` | `/create` | Create new patient | ✅ |
| `PUT` | `/edit/{patient_id}` | Update patient data | ✅ |
| `DELETE` | `/delete/{patient_id}` | Delete patient | ✅ |

---

## 🏗️ Data Models

### 👤 Patient Model
```python
{
  "id": "P001",
  "name": "John Doe",
  "city": "Mumbai",
  "age": 30,
  "gender": "male",
  "height": 1.75,
  "weight": 70.5,
  "bmi": 23.0,      # Automatically calculated
  "verdict": "Normal weight"  # Automatically determined
}
```

### 📊 Health Categories
- **🔵 Underweight**: BMI < 18.5
- **🟢 Normal weight**: BMI 18.5 - 24.9
- **🟡 Overweight**: BMI 25.0 - 29.9
- **🔴 Obesity**: BMI ≥ 30.0

---

## 💻 Usage Examples

### 🆕 Create a New Patient
```bash
curl -X POST "http://localhost:8000/create" \
     -H "Content-Type: application/json" \
     -d '{
       "id": "P007",
       "name": "Alice Johnson",
       "city": "Delhi",
       "age": 28,
       "gender": "female",
       "height": 1.65,
       "weight": 58.0
     }'
```

### 🔍 Get Patient by ID
```bash
curl -X GET "http://localhost:8000/patient/P007"
```

### 📊 Sort Patients
```bash
# Sort by BMI (descending)
curl -X GET "http://localhost:8000/sort?sort_by=bmi&order=desc"

# Sort by weight (ascending)
curl -X GET "http://localhost:8000/sort?sort_by=weight&order=asc"
```

### ✏️ Update Patient
```bash
curl -X PUT "http://localhost:8000/edit/P007" \
     -H "Content-Type: application/json" \
     -d '{
       "age": 29,
       "weight": 60.0
     }'
```

---

## 🧪 Pydantic Examples

The project includes comprehensive Pydantic examples in the `Pydantic/` folder:

| File | Description |
|------|-------------|
| `1. Pydantic.py` | Basic Pydantic model usage |
| `2. Field_Validator.py` | Custom field validation |
| `3. Model_Validator.py` | Model-level validation |
| `4. Computed_Field.py` | Computed fields example |
| `5. Nested_Model.py` | Nested model structures |

---

## 📁 Project Structure

```
FastAPI/
├── 📄 main.py                 # Main FastAPI application
├── 📄 patients.json           # Patient data storage
├── 📄 README.md              # This file
├── 🐍 FastAPI/               # Virtual environment
└── 📚 Pydantic/              # Pydantic examples
    ├── 1. Pydantic.py
    ├── 2. Field_Validator.py
    ├── 3. Model_Validator.py
    ├── 4. Computed_Field.py
    └── 5. Nested_Model.py
```

---

## 🔧 Configuration

### Environment Variables
Currently, the application uses JSON file storage. For production use, consider:
- Database integration (PostgreSQL, MongoDB)
- Environment-based configuration
- Logging configuration
- Security middleware

---

## 🚀 Deployment

### Local Development
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker (Optional)
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## 🤝 Contributing

1. 🍴 Fork the repository
2. 🌿 Create a feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 Commit your changes (`git commit -m 'Add amazing feature'`)
4. 📤 Push to the branch (`git push origin feature/amazing-feature`)
5. 🔄 Open a Pull Request

---

## 📋 TODO / Roadmap

- [ ] 🗄️ Database integration (PostgreSQL/MongoDB)
- [ ] 🔐 Authentication and authorization
- [ ] 📧 Email notifications
- [ ] 📱 Frontend interface
- [ ] 🧪 Unit tests
- [ ] 📊 Advanced analytics dashboard
- [ ] 🔍 Search functionality
- [ ] 📥 Data import/export features
- [ ] 🏥 Multi-clinic support

---

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **FastAPI** | Web framework | 0.116.1 |
| **Pydantic** | Data validation | 2.11.7 |
| **Uvicorn** | ASGI server | 0.35.0 |
| **Python** | Programming language | 3.10+ |
| **JSON** | Data storage | Native |

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<div align="center">

### 🌟 Star this repository if you found it helpful! 

**Built using FastAPI and Python**

*Happy Coding! 🚀*

</div>
