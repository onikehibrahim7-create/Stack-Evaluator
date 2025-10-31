import re

# ----------------------------------------------------
# 1. Stack Class Implementation
# ----------------------------------------------------

class Stack:
    """A simple Stack implementation using a Python list (LIFO)."""
    def __init__(self):
        self.items = []

    def is_empty(self):
        """Returns True if the stack is empty."""
        return not self.items

    def push(self, item):
        """Adds an item to the top of the stack."""
        self.items.append(item)

    def pop(self):
        """Removes and returns the item from the top of the stack."""
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("pop from empty stack")

    def peek(self):
        """Returns the item at the top of the stack without removing it."""
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("peek from empty stack")

# ----------------------------------------------------
# 2. Evaluation Helper Functions
# ----------------------------------------------------

def precedence(op):
    """Defines the precedence of operators."""
    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0  # For parentheses

def apply_op(op, b, a):
    """Applies the operation 'op' to operands 'a' and 'b' (a OP b)."""
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/':
        if b == 0:
            raise ValueError("Division by zero")
        # Use float division for accuracy
        return a / b

def apply_top_operator(values_stack, ops_stack):
    """Pops an operator and two operands, calculates the result, and pushes it back."""
    op = ops_stack.pop()
    # Pop b first, then a (since a was pushed first, it's on the bottom)
    val2 = values_stack.pop()
    val1 = values_stack.pop()
    
    # Calculate and push result
    result = apply_op(op, val2, val1)
    values_stack.push(result)


def evaluate_expression(expression):
    """Evaluates a single mathematical expression using two stacks."""
    
    # Use re.findall to split the expression into tokens (numbers, operators, parentheses)
    # The pattern matches: numbers (including decimals), operators, or parentheses
    tokens = re.findall(r'(\d+\.?\d*|\+|\-|\*|\/|\(|\))', expression.replace(' ', ''))

    values = Stack() # For operands (numbers)
    ops = Stack()    # For operators

    i = 0
    while i < len(tokens):
        token = tokens[i]

        # 1. Handle Numbers
        if re.match(r'^\d+\.?\d*$', token):
            values.push(float(token))

        # 2. Handle Parentheses
        elif token == '(':
            ops.push(token)
            
        elif token == ')':
            # Evaluate until matching '('
            while not ops.is_empty() and ops.peek() != '(':
                if values.size() < 2: 
                     raise ValueError("Mal-formed expression: Missing operand.")
                apply_top_operator(values, ops)
            
            if ops.is_empty():
                 raise ValueError("Mal-formed expression: Unbalanced parentheses.")
            
            ops.pop() # Pop the matching '('
            
        # 3. Handle Operators (+, -, *, /)
        elif token in ('+', '-', '*', '/'):
            # Precedence check: Apply previous operators with higher or equal precedence
            while (not ops.is_empty() and 
                   ops.peek() != '(' and 
                   precedence(ops.peek()) >= precedence(token)):
                if values.size() < 2: 
                     raise ValueError("Mal-formed expression: Missing operand.")
                apply_top_operator(values, ops)
            
            # Push the current operator
            ops.push(token)
        
        # NOTE: A simple implementation doesn't strictly handle unary minus 
        # (e.g., -5 * 2) unless tokens are parsed intelligently. 
        # For simplicity, this parser assumes standard binary infix expressions 
        # as seen in the assignment examples.

        i += 1

    # 4. Final Evaluation: Apply any remaining operators
    while not ops.is_empty():
        if ops.peek() == '(':
            raise ValueError("Mal-formed expression: Unbalanced parentheses.")
        if values.size() < 2: 
             raise ValueError("Mal-formed expression: Missing operand.")
        apply_top_operator(values, ops)

    # 5. The result is the final value on the stack
    if values.size() != 1:
        raise ValueError("Mal-formed expression: Final evaluation error.")
        
    # Return result as integer to match required output format (13, 17, -10)
    return int(values.pop()) 

# ----------------------------------------------------
# 3. File I/O Implementation
# ----------------------------------------------------

def process_files(input_filename="input.txt", output_filename="output.txt"):
    """Reads, evaluates, and writes results to files."""
    
    results_to_write = []
    
    # 1. Read and Process Input
    try:
        with open(input_filename, 'r') as infile:
            lines = infile.readlines()
            
            for line in lines:
                clean_line = line.strip()
                
                # Check for the separator line
                if clean_line.startswith('-----'):
                    results_to_write.append(clean_line)
                    
                # Check for an expression
                elif clean_line:
                    try:
                        # Evaluate the expression
                        result = evaluate_expression(clean_line)
                        results_to_write.append(str(result))
                        
                    except Exception as e:
                        # Catch evaluation errors (e.g., division by zero, malformed)
                        results_to_write.append(f"ERROR: {clean_line} -> {e}")
                        
                # Handle empty lines
                # else:
                #     results_to_write.append("") 
                        
    except FileNotFoundError:
        print(f"Error: Input file '{input_filename}' not found.")
        return

    # 2. Write Output
    try:
        with open(output_filename, 'w') as outfile:
            # Write each item, joined by a newline, and end with a final newline
            outfile.write('\n'.join(results_to_write) + '\n') 
        print(f"✅ Success: Evaluated expressions and wrote results to '{output_filename}'.")
        
    except IOError:
        print(f"❌ Error writing to output file '{output_filename}'.")


# ----------------------------------------------------
# 4. Main Execution
# ----------------------------------------------------

if __name__ == "__main__":
    
    # Create sample input.txt based on the assignment (Task 3.A)
    sample_input = [
        "3+5*2", 
        "(8/4) +7*2", 
        "-----", 
        "10-(2+3)*4"
    ]
    
    try:
        with open("input.txt", 'w') as f:
            f.write('\n'.join(sample_input))
        print("📝 Created sample 'input.txt' for testing.")
        
        # Run the main processing function
        process_files("input.txt", "output.txt")

    except Exception as e:
        print(f"An unexpected error occurred during execution: {e}")