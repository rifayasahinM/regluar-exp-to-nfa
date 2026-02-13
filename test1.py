import re
from typing import List, Tuple

# ---------------------------------------
# Token Definition
# ---------------------------------------

class Token:
    """
    Represents a lexical token with type, value, line number, and column.
    """

    def __init__(self, token_type: str, value: str, line: int, column: int):
        self.token_type = token_type
        self.value = value
        self.line = line
        self.column = column

    def __repr__(self):
        return f"Token({self.token_type}, {self.value}, Line: {self.line}, Column: {self.column})"


# ---------------------------------------
# Lexer Class
# ---------------------------------------

class Lexer:
    """
    A simple lexical analyzer that tokenizes source code.
    """

    # Define token specification as regex patterns
    token_specification = [

        # Comments
        ('MULTI_COMMENT', r'/\*[\s\S]*?\*/'),
        ('SINGLE_COMMENT', r'//.*'),

        # Keywords
        ('KEYWORD', r'\b(int|float|char|double|if|else|while|for|return|void|break|continue)\b'),

        # Identifiers
        ('IDENTIFIER', r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'),

        # Numbers
        ('FLOAT', r'\b\d+\.\d+\b'),
        ('INTEGER', r'\b\d+\b'),

        # Operators
        ('OPERATOR', r'\+\+|--|==|!=|<=|>=|\+|-|\*|/|=|<|>'),

        # Delimiters
        ('DELIMITER', r'[()\[\]{},;]'),

        # String literals
        ('STRING', r'"[^"\n]*"'),

        # Newlines
        ('NEWLINE', r'\n'),

        # Whitespace
        ('SKIP', r'[ \t]+'),

        # Any other character
        ('MISMATCH', r'.'),
    ]

    def __init__(self, code: str):
        self.code = code
        self.tokens: List[Token] = []
        self.line = 1
        self.column = 1

        # Compile the combined regex
        self.regex = re.compile(
            '|'.join(f'(?P<{pair[0]}>{pair[1]})' for pair in self.token_specification)
        )

    # ---------------------------------------
    # Tokenize Function
    # ---------------------------------------

    def tokenize(self) -> List[Token]:
        """
        Tokenizes the input source code and returns a list of tokens.
        """

        for match in self.regex.finditer(self.code):
            token_type = match.lastgroup
            value = match.group()

            if token_type == 'NEWLINE':
                self.line += 1
                self.column = 1
                continue

            elif token_type == 'SKIP':
                self.column += len(value)
                continue

            elif token_type == 'SINGLE_COMMENT' or token_type == 'MULTI_COMMENT':
                self.column += len(value)
                continue

            elif token_type == 'MISMATCH':
                raise RuntimeError(f'Unexpected character {value!r} at Line {self.line}')

            else:
                token = Token(token_type, value, self.line, self.column)
                self.tokens.append(token)
                self.column += len(value)

        return self.tokens


# ---------------------------------------
# Example Usage
# ---------------------------------------

if __name__ == "__main__":

    sample_code = """
    int main() {
        int x = 10;
        float y = 20.5;

        if (x < y) {
            x++;
        }

        // This is a comment
        return 0;
    }
    """

    lexer = Lexer(sample_code)
    tokens = lexer.tokenize()

    for token in tokens:
        print(token)
