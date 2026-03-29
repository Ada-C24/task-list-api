# Task List API

> **Note**: This is a course project from [Ada Developer Academy](https://adadeveloperacademy.org/). The project framework and requirements were provided by Ada, and I have implemented all the functionality across waves 1-7 to meet the course specifications.


## Local Development Setup

### Prerequisites
- Python 3.13+
- PostgreSQL
- pip and virtual environment

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task-list-api
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` with your local database credentials and Slack token (if needed).

5. **Create local database**
   ```bash
   createdb task_list_api_development
   createdb task_list_api_test
   ```

6. **Run database migrations**
   ```bash
   flask db upgrade
   ```

7. **Run the application**
   ```bash
   flask run
   ```

The API will be available at `http://localhost:5000`

### Running Tests

```bash
pytest
# Or use the provided test script
./test.sh
```

