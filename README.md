# AVL Tree Visualizer

An interactive web application for visualizing insertion and deletion operations in AVL (Adelson-Velsky and Landis) trees with automatic balancing.

## Project Information

**Project Title:** Visualization of Insertion and Deletion Operations in AVL Tree  
**Made by:** Nischal Ghimire  
**Roll No:** 080BCT050

## About AVL Trees

AVL trees are self-balancing binary search trees where the height difference between left and right subtrees (balance factor) of any node is at most 1. This ensures O(log n) time complexity for search, insertion, and deletion operations.

## Features

- **Interactive Visualization**: Real-time graphical representation of the AVL tree structure
- **Insert Operation**: Add nodes while maintaining AVL balance property
- **Delete Operation**: Remove nodes with automatic rebalancing
- **Color-Coded Nodes**: 
  - Green: Perfectly balanced (balance factor = 0)
  - Yellow: Acceptable imbalance (balance factor = ±1)
  - Red: Critical imbalance requiring rotation
- **Operations Log**: Step-by-step display of all operations including rotations
- **Node Information**: Shows height and balance factor for each node
- **Sample Data**: Quick test button to insert multiple values

## Technology Stack

- **Python 3.x**
- **Streamlit**: Web application framework
- **Matplotlib**: Tree visualization
- **NumPy**: Numerical operations

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Local Setup

1. Clone the repository:
```bash
git clone <your-repository-url>
cd avl-tree-visualizer
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser and navigate to:
```
http://localhost:8501
```

## File Structure

```
avl-tree-visualizer/
│
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## Usage Guide

### Inserting Values

1. Enter a number in the input field
2. Click the "Insert" button
3. Watch the tree automatically balance itself
4. Check the operations log for detailed steps

### Deleting Values

1. Enter the value you want to delete
2. Click the "Delete" button
3. The tree will rebalance if necessary
4. View the deletion process in the operations log

### Quick Testing

Use the "Insert Sample" button to quickly add values: 10, 20, 30, 40, 50. This demonstrates multiple rotations and rebalancing operations.

### Understanding the Visualization

- **Node Color**: Indicates balance state
- **h**: Height of the node
- **b**: Balance factor (height of left subtree - height of right subtree)
- **Lines**: Connect parent and child nodes

## AVL Tree Operations

### Rotation Types

The application performs four types of rotations to maintain balance:

1. **Left-Left (LL)**: Single right rotation
2. **Right-Right (RR)**: Single left rotation
3. **Left-Right (LR)**: Left rotation followed by right rotation
4. **Right-Left (RL)**: Right rotation followed by left rotation

### Balance Factor Rules

- Balance factor = Height(left subtree) - Height(right subtree)
- Valid range: -1, 0, or 1
- If balance factor > 1 or < -1, rotation is triggered


## Requirements

```
streamlit
matplotlib
numpy
```


**Note**: This project is designed for educational purposes to demonstrate AVL tree operations and self-balancing properties.