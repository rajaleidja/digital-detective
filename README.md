# 🔍 OSINT CLI Tool

OSINT CLI Tool is a tool for gathering information by name, IP address, and username.

## 🚀 Installation

### 1️⃣ **Clone the repository**
```bash
git clone https://github.com/YOUR-REPOSITORY/osint-cli-tool.git
cd osint-cli-tool
```

### 2️⃣ **Create a virtual environment and install dependencies**
```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/macOS
venv\Scripts\activate     # For Windows
pip install -r requirements.txt
export PYTHONPATH=$(pwd) # if needed
```

### 3️⃣ **Configure API keys**
```bash
SERP_API_KEY=spokeo_api_key # from https://serpapi.com/
ABSTRACT_GEO_API_KEY=ipinfo_api_key # from https://www.abstractapi.com/api/ip-geolocation-api 
```

## 🔧 Usage

### 📌 Search by name
```bash
python src/data_digger.py -n "John Doe"
```
### 📌 Search by name
```bash
python src/data_digger.py -ip 8.8.8.8
```
### 📌 Search by name
```bash
python src/data_digger.py -un johndoe
```
### 📌 Search by name
```bash
python src/data_digger.py --help
```