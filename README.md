# Dataset Explorer CLI

A simple command-line application built with Python and Pandas to explore CSV datasets. This project allows users to load a dataset and perform basic exploratory operations such as viewing rows, checking dataset dimensions, displaying column names, and identifying missing values.

## Features

* Load CSV datasets
* Display dataset information
* View dataset shape (rows and columns)
* Generate summary statistics
* View first 5 rows
* View last 5 rows
* Display column names
* Check missing values
* User-friendly menu using PrettyTable

## Technologies Used

* Python 3
* Pandas
* PrettyTable

## Project Structure

```
dataset-explorer-cli/
│
├── main.py
├── data.csv
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project folder

```bash
cd dataset-explorer-cli
```

3. Install dependencies

```bash
pip install pandas prettytable
```

## Usage

Run the application:

```bash
python main.py
```

### Menu Options

| Option | Description              |
| ------ | ------------------------ |
| 1      | Load Dataset             |
| 2      | Show Dataset Information |
| 3      | Dataset Shape            |
| 4      | Summary Statistics       |
| 5      | View First 5 Rows        |
| 6      | View Last 5 Rows         |
| 7      | Show Column Names        |
| 8      | Missing Values           |
| 9      | Exit                     |

## Example Dataset

The application works with CSV files such as:

```csv
Name,Age,House
Harry Potter,17,Gryffindor
Hermione Granger,17,Gryffindor
Ron Weasley,17,Gryffindor
```

## Learning Outcomes

This project helped practice:

* Python functions
* Conditional statements
* Loops
* Exception handling
* Working with CSV files
* Basic Pandas operations
* Command-line interface development
* Git and GitHub workflow

## Future Improvements

* Search specific columns
* Filter dataset records
* Export reports
* Data visualization
* Object-Oriented Programming (OOP) version
* Support for Excel files

## Author

Sri Hasitha G
Aspiring AI/ML Engineer
