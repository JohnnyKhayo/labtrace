# LabTrace - Laboratory Sample Tracking System

LabTrace is a laboratory sample management application built with Python, Streamlit, and SQLite.

It helps laboratory personnel organize and monitor laboratory samples through a centralized system for registering specimens, retrieving records, searching samples, updating processing statuses, and managing laboratory information.

The application also provides a summary dashboard for monitoring registered samples and their distribution across different processing stages.

## Features

- Sample registration and management
- Sample listing and record retrieval
- Search samples by Sample ID or sample type
- Update sample processing statuses
- Delete samples with confirmation
- Sample input validation using regular expressions
- Unique Sample ID enforcement
- Processing status validation
- Dashboard with sample statistics
- User authentication and account management
- Secure password hashing
- User role information
- SQLite database storage
- Persistent data storage
- Database error handling
- CSV export of sample records

## Technologies Used

- Python
- Streamlit
- SQLite
- Regular Expressions
- Object-Oriented Programming
- Git and GitHub

## Project Structure

```text
LabTrace/
│
├── main.py
├── database.py
├── sample.py
├── auth.py
├── labtrace.db
├── requirements.txt
├── README.md
└── .gitignore




# LabTrace - Laboratory Sample Tracking System

LabTrace is a laboratory sample management application built with Python, Streamlit, and SQLite.

It helps laboratory personnel organize and monitor laboratory samples by providing a centralized system for registering specimens, viewing records, searching samples, updating processing statuses, and managing sample information.

The application also provides a summary dashboard that displays the total number of registered samples and their distribution across different processing stages.

## Features
- Sample management dashboard
- Total number of registered samples
- Sample distribution by processing status
- Laboratory sample registration
- Sample listing and record retrieval
- Search samples by Sample ID or sample type
- Update sample processing status
- Delete samples with confirmation
- Sample input validation
- Unique Sample ID enforcement
- Processing status validation
- SQLite database storage
- Persistent sample records
- Database error handling

## Technologies Used

- Python
- Streamlit
- SQLite
- Regular Expressions
- Object-Oriented Programming
- Git and GitHub

## Project Structure

```text
LabTrace/
│
├── main.py
├── database.py
├── sample.py
├── labtrace.db
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/JohnnyKhayo/labtrace.git
```

### 2. Navigate into the project directory

```bash
cd LabTrace
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run main.py
```

The application will open in your default web browser.

## Application Architecture

LabTrace separates its responsibilities into four main Python modules.

### main.py

Handles the Streamlit user interface and application logic.

It includes:
- Sample registration and management
- Sample listing and searching
- Sample status updates and deletion
- Dashboard statistics
- CSV export
- User authentication interface
- User input handling and feedback messages

### database.py

Handles SQLite database operations, including:
- Establishing database connections
- Initializing database tables
- Adding and retrieving sample records
- Updating sample information
- Deleting sample records

### sample.py

Contains the `Sample` class and sample validation logic.

It is responsible for:

- Representing individual laboratory samples
- Validating sample identifiers
- Checking required sample information
- Validating processing statuses
- Managing sample status transitions

## auth.py
Handles user authentication and account-related operations, including:
- Creating the users table
- User account registration
- Password hashing and verification
- User authentication
- Secure password handling
- Storing user role information

## Database

LabTrace uses SQLite to store laboratory sample records.

The `samples` table contains the following fields:

| Field | Description |
|---|---|
| ID | Unique database record identifier |
| Sample ID | Unique laboratory sample identifier |
| Sample Type | Type of laboratory specimen |
| Collected By | Person responsible for collecting the specimen |
| Status | Current sample processing status |
| Notes | Optional additional sample information |

The application also maintains a users table for user authentication and account information.

SQLite provides persistent local storage without requiring a separate database server.

Database tables are initialized automatically by the application.

## Sample Processing Workflow

Each registered sample is assigned a processing status to help monitor its progress through the laboratory.

The application supports four statuses:
- Collected: The sample has been registered in the system.
- Processing: The sample is undergoing laboratory processing.
- Completed: Processing has been completed.
- Archived: The sample has reached the archived stage.
The Sample class defines the permitted statuses and validates status changes.

## Sample Validation

Sample records are validated before being added to the database.

Validation checks include:
- Sample IDs must not be empty.
- Sample IDs can only contain letters, numbers, and hyphens.
- Sample type must be provided and contain at least one letter.
- Collector information must be provided and contain at least one letter.
- Sample status must be one of the predefined statuses.
- Duplicate Sample IDs are rejected.
The database also enforces constraints such as unique Sample IDs and non-null required fields.

## Search and Filtering

The application allows users to locate registered samples using:
- Sample ID
- Sample type
Searches are case-insensitive, making it easier to retrieve records without matching exact capitalization.

## Summary Dashboard

The dashboard provides an overview of registered laboratory samples.

It displays:
- Total number of registered samples
- Number of samples in each processing status
This helps users monitor sample distribution across the laboratory workflow.

## Data Export
LabTrace supports exporting sample records in CSV format, allowing users to download and use laboratory records outside the application.

The export functionality uses Python's built-in csv and io modules together with Streamlit's download functionality.

## Dependencies
LabTrace uses Streamlit as its main third-party dependency.

Other operations rely on Python's built-in modules, including:
- sqlite3 for database connectivity
- hashlib for password hashing
- secrets for secure random values
- hmac for secure comparison
- re for regular expression validation
- csv for CSV generation
- io for in-memory file handling
These standard library modules do not require separate installation.

SQLite is included with Python through the sqlite3 module and does not need to be installed separately.

Install the required third-party packages using:

```bash
pip install -r requirements.txt
```


## Future Improvements

## Future Improvements

- Integration of web scraping to retrieve and extract standard laboratory specimen handling guidelines from external sources.
- Automated retrieval and parsing of specimen-specific storage and transportation recommendations.
- Sample processing history and audit logging.
- Advanced search and filtering capabilities.
- Role-based access control and administrative user management.
- Automated unit and integration testing.
- Database backup and recovery mechanisms.
- Improved application deployment and configuration management.
- Integration with external laboratory information systems.

## License

This project is licensed under the MIT License. Feel free to use and modify this script as you see fit.

### Author:
Johnstone Khayo
GitHub: https://github.com/JohnnyKhayo