# FP-Growth & Association Rules

A from-scratch Python implementation of the **FP-Growth** algorithm for mining frequent itemsets and generating association rules. Data Mining course project.

## Features
- Builds and prints the FP-Tree
- Mines frequent itemsets using conditional pattern bases
- Generates rules with **support**, **confidence** and **lift**
- Compares four support/confidence settings

No external mining library is used; pandas only reads the input file.

## Project Structure
```
├── main.py                  # Implementation
├── Horizontal_Format.xlsx   # Input transactions
├── output.txt               # Sample output
└── requirements.txt
```

## Getting Started
```bash
pip install -r requirements.txt
python main.py
```

## Input Format
An Excel file with the transaction ID in the first column and comma-separated items in the second.

| TiD | items |
|-----|-------|
| 1 | M,O,N,K,E,Y |
| 2 | D,O,N,K,E,Y |
| 3 | M,A,K,E |
| 4 | M,U,C,K,Y |
| 5 | C,O,O,K,I,E |

Repeated items in a transaction are counted once.

## Results
| Min Support | Min Confidence | Frequent Itemsets | Rules |
|-------------|----------------|-------------------|-------|
| 0.2 | 0.6 | 149 | 694 |
| 0.4 | 0.7 | 39 | 104 |
| 0.6 | 0.8 | 11 | 9 |
| 0.8 | 0.9 | 3 | 1 |

Raising the thresholds sharply reduces the number of itemsets and rules.

## Authors
- Hamdy
- Khalid
