# Factorial API

High-performance Django REST API for computing factorials with caching.

## Requirements

- Python 3.9 or higher
- pip (Python package manager)

## Step-by-Step Installation

### Step 1: Navigate to Project Directory
```bash
cd "Future Studio"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**On macOS/Linux:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Required Packages
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install django djangorestframework
```

### Step 5: Run Database Migrations (Optional)
```bash
python manage.py migrate
```

### Step 6: Start the Server
```bash
python manage.py runserver 8000
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

### Step 7: Test the API
Open a new terminal and run:
```bash
curl http://127.0.0.1:8000/factorial/10/
```

Expected output:
```json
{
  "Number": 10,
  "Factorial": "3628800",
  "Digits": 7,
  "computed_at": "2026-01-28T10:18:40.379495Z",
  "Cached": false
}
```

## API Documentation

### Endpoint
```
GET /factorial/<n>/
```

### Parameters
- `n`: Integer between 1 and 20,000

### Example Request
```bash
curl http://127.0.0.1:8000/factorial/10/
```

### Example Response
```json
{
  "Number": 10,
  "Factorial": "3628800",
  "Digits": 7,
  "computed_at": "2026-01-28T10:18:40.379495Z",
  "Cached": false
}
```

## Features

- Computes factorial for numbers 1-20,000
- In-memory caching (1 hour)
- Rate limiting: 50 requests/second
- Response time: <100ms
- Handles large numbers (factorial(20000) = 77,338 digits)

## Testing

### Basic Tests
```bash
# Test small factorial
curl http://127.0.0.1:8000/factorial/4/
# Output: {"Number":4,"Factorial":"24","Digits":2,...}

# Test medium factorial
curl http://127.0.0.1:8000/factorial/100/
# Output: {"Number":100,"Factorial":"933262154...","Digits":158,...}

# Test large factorial
curl http://127.0.0.1:8000/factorial/1000/
# Output: {"Number":1000,"Factorial":"402387260...","Digits":2568,...}

# Test maximum limit
curl http://127.0.0.1:8000/factorial/20000/
# Output: {"Number":20000,"Factorial":"181...","Digits":77338,...}
```

### Test Caching
Run the same request twice to see caching in action:
```bash
curl http://127.0.0.1:8000/factorial/500/
# "Cached":false (first request)

curl http://127.0.0.1:8000/factorial/500/
# "Cached":true (second request - faster)
```

### Test Error Handling
```bash
# Test below minimum
curl http://127.0.0.1:8000/factorial/0/
# Output: {"error":"n must be between 1 and 20000"}

# Test above maximum
curl http://127.0.0.1:8000/factorial/20001/
# Output: {"error":"n must be between 1 and 20000"}
```

## Troubleshooting

### Virtual Environment Not Activating
Make sure you're in the correct directory:
```bash
pwd  # Check current directory
ls venv  # Should show venv folder
```

### Deactivate Virtual Environment
When you're done working:
```bash
deactivate
```

### Port Already in Use
If port 8000 is busy, use a different port:
```bash
python manage.py runserver 8080
```

### Module Not Found Error
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Server Won't Start
Check for typos in command:
```bash
python manage.py runserver
```
(Not "runsrver" or "runserver8000")

## Stopping the Server

Press `CTRL + C` in the terminal where the server is running.

## Project Structure

```
Future Studio/
├── fact/               # App containing factorial logic
│   ├── views.py        # API view with factorial computation
│   └── urls.py         # App URL routing
├── future/             # Project settings
│   ├── settings.py     # Django & DRF configuration
│   └── urls.py         # Main URL routing
└── manage.py           # Django management script
```

## Error Handling

Invalid input returns error message:
```bash
curl http://127.0.0.1:8000/factorial/0/
# {"error":"n must be between 1 and 20000"}
```