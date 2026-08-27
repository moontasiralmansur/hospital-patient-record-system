# Hospital Patient Record System

A small command-line application for managing hospital patient records. It lets a user add, update, delete, search, and view patient records from a simple interactive menu. This is an academic/educational CLI project written in pure Python with no third-party packages.

## Academic Information

This is an academic project developed as part of coursework at the University of Liberal Arts Bangladesh (ULAB). This repository is intended for educational and archival purposes.

- **Author:** Moontasir Al Mansur
- **Institution:** University of Liberal Arts Bangladesh (ULAB)
- **Course:** CSE1202 (Structured Programming Lab)

## Project Overview

The Hospital Patient Record System (HPRS) is a single-file Python program that stores patient information in a JSON file. Records include patient ID, name, age, gender, phone number, blood group, diagnosis, and treatment plan. It is intended as a small academic project and is **not** a production-ready hospital information system.

## Features

1. Add New Patient
2. Update Existing Patient Record
3. Delete a Patient Record
4. Search Patient by ID
5. View All Patient Records
6. About
7. Exit

## Requirements

- Python 3 (any modern 3.x version)
- Standard library only (`json`, `os`, `random`)
- No third-party packages are required

## How to Run

1. Install Python 3 from [python.org](https://www.python.org/downloads/).
2. Clone the repository:
   ```
   git clone <repository-url>
   ```
3. Navigate into the project directory:
   ```
   cd hospital-patient-record-system
   ```
4. Run the application:
   ```
   python hprs.py
   ```

The application loads and saves patient data in `data.json`, which is located relative to the current working directory. Running the command from the project directory is recommended so the file is created and read there.

## How Data Is Stored

- The project uses **JSON** rather than a database.
- `data.json` is the local JSON data store. When the application is used, patient records are stored in this file.
- The repository contains `data.json` with exactly `[]` as its content. This empty file demonstrates the expected JSON structure without including any patient information.
- Patient records are added to `data.json` when the application is used.
- Real patient information must **never** be committed to a public GitHub repository.

## Usage / Menu Options

The main menu is shown when the application starts:

```
================================================
 Hospital Patient Record System
================================================
1. Add New Patient
2. Update Existing Patient Record
3. Delete a Patient Record
4. Search Patient by ID
5. View All Patient Records
6. About
7. Exit
================================================
```

The user selects an option by entering its number from the menu. Option **6 (About)** displays "Developed by Moontasir Al Mansur at ULAB", and option **7 (Exit)** closes the application. When updating a record, leave an input blank to keep the current value.

## Validation Rules

- **Phone number:** must be exactly 11 digits, following the standard format commonly used for Bangladeshi mobile numbers.
- **Gender:** must be one of `Male`, `Female`, or `Other`.
- **Menu selection:** must be a number between 1 and 7.
- **Age and blood group:** accept any string input without field-specific validation.

## Project Structure

```
hospital-patient-record-system/
├── hprs.py      # The application
├── data.json    # JSON data store (empty by default)
├── README.md
└── .gitignore
```

## Limitations

- CLI-only interface (no graphical or web interface)
- JSON file-based storage (no database)
- No authentication or user accounts
- No encryption of stored records
- No multi-user support
- Not intended for real hospital or production use

These are limitations of the scope of a small academic project.

## Future Improvement Possibilities

- Replace JSON file storage with a real database
- Add search by name or other fields in addition to ID
- Add authentication and role-based access
- Add data validation for fields such as age and blood group
- Build a graphical or web-based interface

## Privacy / Data Warning

This is an educational project. It has no authentication, no encryption, and is not designed to handle real medical data. Do not store real patient information in this application, and never commit real patient records to a public repository.
