import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import numpy as np

st.set_page_config(page_title="AVL Tree Visualizer", layout="wide")

# Initialize session state to keep track of the tree
if 'tree_root' not in st.session_state:
    st.session_state.tree_root = None
if 'operations_log' not in st.session_state:
    st.session_state.operations_log = []

def create_node(key):
    return {'key': key, 'left': None, 'right': None, 'height': 1}

def get_height(node):
    return node['height'] if node else 0

def get_balance(node):
    if not node:
        return 0
    return get_height(node['left']) - get_height(node['right'])

def update_height(node):
    if node:
        left_h = get_height(node['left'])
        right_h = get_height(node['right'])
        node['height'] = 1 + max(left_h, right_h)

def rotate_right(z):
    st.session_state.operations_log.append(f"→ Right rotation at node {z['key']}")
    y = z['left']
    T3 = y['right']
    
    y['right'] = z
    z['left'] = T3
    
    update_height(z)
    update_height(y)
    return y

def rotate_left(z):
    st.session_state.operations_log.append(f"→ Left rotation at node {z['key']}")
    y = z['right']
    T2 = y['left']
    
    y['left'] = z
    z['right'] = T2
    
    update_height(z)
    update_height(y)
    return y

def insert_node(node, key):
    # Base case: found the position to insert
    if not node:
        st.session_state.operations_log.append(f"✓ Inserted {key}")
        return create_node(key)
    
    # Traverse to find correct position
    if key < node['key']:
        node['left'] = insert_node(node['left'], key)
    elif key > node['key']:
        node['right'] = insert_node(node['right'], key)
    else:
        st.session_state.operations_log.append(f"✗ Value {key} already exists in tree")
        return node
    
    # Update height after insertion
    update_height(node)
    balance = get_balance(node)
    
    # Check if tree became unbalanced and fix it
    # Left-Left case: right rotation needed
    if balance > 1 and key < node['left']['key']:
        st.session_state.operations_log.append(f"⚠ Left-Left imbalance detected at {node['key']}")
        return rotate_right(node)
    
    # Right-Right case: left rotation needed
    if balance < -1 and key > node['right']['key']:
        st.session_state.operations_log.append(f"⚠ Right-Right imbalance detected at {node['key']}")
        return rotate_left(node)
    
    # Left-Right case: left then right rotation
    if balance > 1 and key > node['left']['key']:
        st.session_state.operations_log.append(f"⚠ Left-Right imbalance detected at {node['key']}")
        node['left'] = rotate_left(node['left'])
        return rotate_right(node)
    
    # Right-Left case: right then left rotation
    if balance < -1 and key < node['right']['key']:
        st.session_state.operations_log.append(f"⚠ Right-Left imbalance detected at {node['key']}")
        node['right'] = rotate_right(node['right'])
        return rotate_left(node)
    
    return node

def get_min_node(node):
    # Find the leftmost node which has minimum value
    current = node
    while current['left']:
        current = current['left']
    return current

def delete_node(node, key):
    # Base case: key not found
    if not node:
        st.session_state.operations_log.append(f"✗ Value {key} not found in tree")
        return node
    
    # Find the node to delete
    if key < node['key']:
        node['left'] = delete_node(node['left'], key)
    elif key > node['key']:
        node['right'] = delete_node(node['right'], key)
    else:
        # Found the node to delete
        st.session_state.operations_log.append(f"✓ Deleting node {key}")
        
        # Node has one child or no child
        if not node['left']:
            return node['right']
        elif not node['right']:
            return node['left']
        
        # Node has two children: get successor
        temp = get_min_node(node['right'])
        node['key'] = temp['key']
        st.session_state.operations_log.append(f"→ Replaced {key} with successor {temp['key']}")
        node['right'] = delete_node(node['right'], temp['key'])
    
    if not node:
        return node
    
    # Update height and rebalance tree
    update_height(node)
    balance = get_balance(node)
    
    # Left-Left case after deletion
    if balance > 1 and get_balance(node['left']) >= 0:
        return rotate_right(node)
    
    # Left-Right case after deletion
    if balance > 1 and get_balance(node['left']) < 0:
        node['left'] = rotate_left(node['left'])
        return rotate_right(node)
    
    # Right-Right case after deletion
    if balance < -1 and get_balance(node['right']) <= 0:
        return rotate_left(node)
    
    # Right-Left case after deletion
    if balance < -1 and get_balance(node['right']) > 0:
        node['right'] = rotate_right(node['right'])
        return rotate_left(node)
    
    return node

def get_tree_positions(node, x=0, y=0, layer=1, pos_dict=None, x_offset=2):
    # Calculate positions of all nodes for drawing
    if pos_dict is None:
        pos_dict = {}
    
    if node is not None:
        pos_dict[node['key']] = (x, -y)
        
        # Calculate positions for children with proper spacing
        offset = x_offset / layer
        if node['left']:
            get_tree_positions(node['left'], x - offset, y + 1, layer + 1, pos_dict, x_offset)
        if node['right']:
            get_tree_positions(node['right'], x + offset, y + 1, layer + 1, pos_dict, x_offset)
    
    return pos_dict

def draw_tree():
    if st.session_state.tree_root is None:
        st.info("Tree is empty. Insert some values to visualize the AVL tree.")
        return
    
    # Create figure for drawing
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.axis('off')
    
    # Get positions of all nodes
    positions = get_tree_positions(st.session_state.tree_root, x_offset=3)
    
    # Draw edges first so nodes appear on top
    def draw_edges(node, positions):
        if node is None:
            return
        
        if node['left']:
            x1, y1 = positions[node['key']]
            x2, y2 = positions[node['left']['key']]
            ax.plot([x1, x2], [y1, y2], 'k-', linewidth=2, zorder=1)
            draw_edges(node['left'], positions)
        
        if node['right']:
            x1, y1 = positions[node['key']]
            x2, y2 = positions[node['right']['key']]
            ax.plot([x1, x2], [y1, y2], 'k-', linewidth=2, zorder=1)
            draw_edges(node['right'], positions)
    
    draw_edges(st.session_state.tree_root, positions)
    
    # Draw nodes with colors based on balance factor
    def draw_nodes(node, positions):
        if node is None:
            return
        
        x, y = positions[node['key']]
        balance = get_balance(node)
        
        # Choose color based on balance: green for balanced, yellow for slight imbalance, red for critical
        if abs(balance) > 1:
            color = '#ff6b6b'  # Red: needs rotation
        elif balance != 0:
            color = '#ffd93d'  # Yellow: slightly unbalanced but okay
        else:
            color = '#6bcf7f'  # Green: perfectly balanced
        
        # Draw circle for node
        circle = plt.Circle((x, y), 0.3, color=color, ec='black', linewidth=2, zorder=3)
        ax.add_patch(circle)
        
        # Add node value text
        ax.text(x, y, str(node['key']), ha='center', va='center', 
                fontsize=12, fontweight='bold', zorder=4)
        
        # Add height and balance info below node
        info_text = f"h:{node['height']} b:{balance}"
        ax.text(x, y - 0.45, info_text, ha='center', va='top', 
                fontsize=8, color='#555', zorder=4)
        
        # Recursively draw child nodes
        draw_nodes(node['left'], positions)
        draw_nodes(node['right'], positions)
    
    draw_nodes(st.session_state.tree_root, positions)
    
    # Set axis limits with some padding
    if positions:
        x_coords = [pos[0] for pos in positions.values()]
        y_coords = [pos[1] for pos in positions.values()]
        x_margin = 1
        y_margin = 1
        ax.set_xlim(min(x_coords) - x_margin, max(x_coords) + x_margin)
        ax.set_ylim(min(y_coords) - y_margin, max(y_coords) + y_margin)
    
    st.pyplot(fig)
    plt.close()

# Page title and description
st.title("AVL Tree Visualizer")
st.markdown("**Interactive visualization of AVL tree insertion and deletion operations**")

# Project info
st.info("""
**Project:** Visualization of Insertion and Deletion Operations in AVL Tree  
**Made by:** Nischal Ghimire  
**Roll No:** 080BCT050
""")

# Color legend
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("🟢 **Green**: Perfectly balanced (balance factor = 0)")
with col2:
    st.markdown("🟡 **Yellow**: Acceptable imbalance (balance factor = ±1)")
with col3:
    st.markdown("🟥 **Red**: Critical imbalance (needs rotation)")

st.divider()

# Control panel
col_left, col_right = st.columns([2, 1])

with col_left:
    # Input and action buttons
    col_input, col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 1, 1])
    
    with col_input:
        value = st.number_input("Enter value:", min_value=-999, max_value=999, 
                               value=0, step=1, key="value_input")
    
    with col_btn1:
        st.write("")
        st.write("")
        if st.button("Insert", use_container_width=True, type="primary"):
            st.session_state.operations_log = []
            st.session_state.tree_root = insert_node(st.session_state.tree_root, int(value))
            st.rerun()
    
    with col_btn2:
        st.write("")
        st.write("")
        if st.button("Delete", use_container_width=True):
            st.session_state.operations_log = []
            st.session_state.tree_root = delete_node(st.session_state.tree_root, int(value))
            st.rerun()
    
    with col_btn3:
        st.write("")
        st.write("")
        if st.button("Clear Tree", use_container_width=True):
            st.session_state.tree_root = None
            st.session_state.operations_log = ["Tree cleared"]
            st.rerun()

with col_right:
    # Quick insert samples
    st.markdown("**Quick Test:**")
    if st.button("Insert Sample: 10, 20, 30, 40, 50", use_container_width=True):
        st.session_state.operations_log = []
        for val in [10, 20, 30, 40, 50]:
            st.session_state.tree_root = insert_node(st.session_state.tree_root, val)
        st.rerun()

st.divider()

# Main content area
col_tree, col_log = st.columns([3, 1])

with col_tree:
    st.subheader("Tree Visualization")
    draw_tree()

with col_log:
    st.subheader("Operations Log")
    if st.session_state.operations_log:
        log_text = "\n".join(st.session_state.operations_log)
        st.text_area("", value=log_text, height=500, disabled=True, label_visibility="collapsed")
    else:
        st.info("Perform operations to see the log here")

# Footer with additional info
st.divider()
st.markdown("""
**How to use:**
- Enter a number and click **Insert** to add it to the tree
- Enter a number and click **Delete** to remove it from the tree
- The tree automatically balances itself using rotations
- **h** shows node height, **b** shows balance factor
""")