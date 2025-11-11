Vibe Matcher

Vibe Matcher is a small recommendation system that helps users find fashion products matching a particular style or vibe.

Features

Explore products by descriptive vibes such as “cozy winter” or “boho festival look.”

Quickly find the top 3 most relevant products for any vibe query.

Includes sample products with descriptions and tags to enhance matching.

Stores results in a CSV file for easy review.

How It Works

Products are organized in a table with name, description, and tags.

Each product description is converted into a numerical representation for comparison.

A query is compared to all products using similarity calculations.

The system outputs the top matching products for the given query.

Getting Started
Requirements

Python 3.x

Required libraries:

pandas
numpy
scikit-learn
matplotlib
openai

Setup

Clone or download this repository.

Install the required Python packages:

pip install -r requirements.txt

Set your API key in VibeMatcher.py.

Run the main file:

python VibeMatcher.py

Folder Structure
VibeMatcher/
├── data/ # Sample product data (optional)
├── notebooks/
│ └── VibeMatcher.py # Main Python script
├── src/ # Optional modular code files
├── outputs/ # Save query results (CSV)
├── requirements.txt # Required Python packages
└── README.md # Project description

Example Queries

"energetic urban chic" → Finds trendy urban products

"cozy winter vibe" → Finds warm and comfy products

"boho festival look" → Finds festival-style clothing

Author

Yogesh S
