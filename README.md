# Python Regex Engine

A comprehensive regular expression engine implemented from scratch in Python. This project demonstrates the fundamental concepts behind regex pattern matching through a clean, educational implementation.

## Architecture

The engine follows a classic three-phase compilation approach:

1. **Lexical Analysis** (`lexer.py`) - Tokenizes regex patterns into structured tokens
2. **Parsing** (`parser.py`) - Builds an Abstract Syntax Tree (AST) from tokens
3. **Matching** (`matcher.py`) - Executes the AST against input text

## Features

### Basic Pattern Matching
- **Literal characters** - Match exact characters
- **Dot metacharacter** (`.`) - Match any character except newline
- **Anchors** - `^` (start of string), `$` (end of string)
- **Word boundaries** - `\b` (word boundary), `\B` (non-word boundary)

### Quantifiers
- `*` - Zero or more occurrences
- `+` - One or more occurrences  
- `?` - Zero or one occurrence
- `{n}` - Exactly n occurrences
- `{n,}` - n or more occurrences
- `{n,m}` - Between n and m occurrences
- **Lazy quantifiers** - `*?`, `+?`, `??`, `{n,m}?`

### Character Classes
- **Custom classes** - `[abc]`, `[a-z]`, `[0-9]`
- **Negated classes** - `[^abc]`
- **Predefined classes**:
  - `\d` - Digits (0-9)
  - `\D` - Non-digits
  - `\w` - Word characters (a-z, A-Z, 0-9, _)
  - `\W` - Non-word characters
  - `\s` - Whitespace characters
  - `\S` - Non-whitespace characters

### Grouping and Alternation
- **Capturing groups** - `(pattern)` with backreferences `\1`, `\2`
- **Non-capturing groups** - `(?:pattern)`
- **Alternation** - `pattern1|pattern2`

### Advanced Features
- **Lookahead assertions**:
  - `(?=pattern)` - Positive lookahead
  - `(?!pattern)` - Negative lookahead
- **Lookbehind assertions**:
  - `(?<=pattern)` - Positive lookbehind
  - `(?<!pattern)` - Negative lookbehind
- **Backreferences** - Reference captured groups with `\1`, `\2`, etc.

### Flags Support
- `ignorecase` - Case-insensitive matching
- `multiline` - `^` and `$` match line boundaries
- `dotall` - `.` matches newline characters

## Usage

### Basic Example

```python
from lexer import Lexer
from parser import Parser
from matcher import Matcher

# Create and compile a regex pattern
pattern = r"hello\s+world"
lexer = Lexer(pattern)
tokens = lexer.tokenize()
parser = Parser(tokens)
ast = parser.parse()
matcher = Matcher(ast)

# Match against text
text = "hello   world"
match = matcher.match(text)
if match:
    print(f"Match found: '{match.text}' at position {match.start}-{match.end}")
```

### Search and Find All

```python
# Search for first occurrence
match = matcher.search("Say hello world to everyone")
if match:
    print(f"Found: '{match.text}' at position {match.start}")

# Find all occurrences
matches = matcher.findall("hello world, hello universe, hello everyone")
for match in matches:
    print(f"Match: '{match.text}' at {match.start}-{match.end}")
```

### Working with Groups

```python
# Pattern with capturing groups
pattern = r"(\w+)@(\w+\.\w+)"
lexer = Lexer(pattern)
tokens = lexer.tokenize()
parser = Parser(tokens)
ast = parser.parse()
matcher = Matcher(ast)

match = matcher.search("Contact: john@example.com")
if match:
    print(f"Full match: {match.group(0)}")  # john@example.com
    print(f"Username: {match.group(1)}")    # john
    print(f"Domain: {match.group(2)}")      # example.com
```

### Using Flags

```python
# Case-insensitive matching
flags = {"ignorecase": True}
matcher = Matcher(ast, flags)

match = matcher.search("HELLO WORLD")  # Will match "hello world" pattern
```

## File Structure

```
├── lexer.py        # Tokenization of regex patterns
├── parser.py       # AST construction from tokens
├── ast_nodes.py    # AST node definitions
├── matcher.py      # Pattern matching engine
├── regex.py        # Example usage
└── README.md       # This file
```

## Implementation Details

### Lexer (`lexer.py`)
- Converts regex string into a stream of tokens
- Handles escape sequences and special characters
- Supports all standard regex metacharacters

### Parser (`parser.py`)
- Recursive descent parser
- Builds AST with proper operator precedence
- Handles complex constructs like lookarounds and backreferences

### AST Nodes (`ast_nodes.py`)
- Defines all node types in the syntax tree
- Each node type represents a different regex construct
- Clean separation of concerns for different pattern types

### Matcher (`matcher.py`)
- Executes the compiled AST against input text
- Supports multiple matching modes (match, search, findall)
- Implements backtracking for complex patterns
- Handles capturing groups and backreferences

## Examples

### Email Validation
```python
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
# Matches: user@example.com, test.email+tag@domain.co.uk
```

### Phone Number Extraction
```python
pattern = r"\((\d{3})\)\s*(\d{3})-(\d{4})"
# Matches: (555) 123-4567, captures area code, exchange, and number
```

### URL Parsing
```python
pattern = r"https?://([^/]+)(/.*)?$"
# Matches: http://example.com/path, captures domain and path
```

### Word Boundaries
```python
pattern = r"\bcat\b"
# Matches: "cat" in "the cat sat" but not in "concatenate"
```

## Limitations

- No Unicode support (ASCII only)
- Limited optimization compared to production regex engines
- Some advanced features like atomic groups are not implemented
- Performance is educational-focused rather than production-optimized

## Testing

Run the example in `regex.py`:

```bash
python regex.py
```

This will demonstrate basic functionality with the pattern `hello$` against the text "world hello".
