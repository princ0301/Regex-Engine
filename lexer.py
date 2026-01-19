from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional, List


class TokenType(Enum):
    """All possible token types in our regex language"""

    CHAR = auto()  # Regular character (A-Z, a-z, 0-9, etc.)

    STAR = (
        auto()
    )  # * (Zero or more) -> for example: ab*c matches "ac", "abc", "abbc", "abbbbc", etc.
    PLUS = (
        auto()
    )  # + (One or more) -> for example: ab+c matches "abc" and "abbc", but not "ac".
    QUESTION = (
        auto()
    )  # ? (Zero or one) -> for example: colou?r matches both "color" and "colour".

    # Range quantifiers - generally used together
    # For example,
    # {n}: Matches the preceding token exactly n times.
    # {n,}: Matches the preceding token n or more times.
    # {n,m}: Matches the preceding token at least n times but no more than m times
    LBRACE = auto()
    RBRACE = auto()
    COMMA = auto()

    # http|https matches "http" or "https"
    PIPE = auto()

    # Grouping
    # Generally has 2 purposes:
    # 1. Quantifier - (ha)+ matches "ha", "haha", "hahaha". Without parens, ha+ would match "ha", "haa", "haaa".
    # 2. Capture Grouping - to capture the matched text. For example, if we have regex like (\d{3})-(\d{4}) used on "555-1212", it captures "555" as group 1 and "1212" as group 2.
    LPAREN = auto()  # (
    RPAREN = auto()  # )

    # Character classes
    # Matches any single character that is present inside the brackets.
    # Example: gr[ae]y matches both "gray" and "grey". [0-9] matches any single digit.
    LBRACKET = auto()  # [
    RBRACKET = auto()  # ]

    # When used as the first character inside a character class ([...]), it negates the set. It matches any single character not in the set.
    # Example: [^aeiou] matches any single character that is not a lowercase vowel (e.g., "b", "c", "1", "$").
    CARET = auto()  # ^
    # When used inside a character class ([...]) between two characters, it defines a range.
    # Example: [a-z] matches any lowercase letter. [a-zA-Z0-9] matches any alphanumeric character.
    DASH = auto()  # -

    # Special characters
    # The "wildcard." It matches any single character except (usually) a newline character (\n).
    # Example: h.t matches "hat", "hot", "h8t", "h&t", etc.
    DOT = auto()  # .
    # An anchor. It asserts that the current position is the end of the string (or the end of a line in multiline mode).
    # Example: world$ matches "hello world" but does not match "world peace".
    DOLLAR = auto()  # $
    # The escape character. It has two main jobs:
    # It removes the special meaning from a metacharacter.
    # It signals the start of a special sequence (like \d).
    # Example (Escape): To match a literal dot, you use \.. To match a literal plus sign, you use \+.
    # Example (Sequence): \d matches a digit.
    BACKSLASH = auto()  # \ (for escape sequences)

    # Special escape sequences
    DIGIT = auto()  # \d - Matches any digit. Equivalent to [0-9].
    NON_DIGIT = auto()  # \D -Matches any non-digit. Equivalent to [^0-9].
    WORD = (
        auto()
    )  # \w - Matches any word character (alphanumeric plus underscore). Equivalent to [a-zA-Z0-9_].
    NON_WORD = (
        auto()
    )  # \W - Matches any non-word character. Equivalent to [^a-zA-Z0-9_].
    WHITESPACE = (
        auto()
    )  # \s - Matches any whitespace character (space, tab, newline, etc.). Equivalent to [ \t\n\r\f\v].
    NON_WHITESPACE = (
        auto()
    )  # \S - Matches any non-whitespace character. Equivalent to [^ \t\n\r\f\v].

    # Word boundary - Matches the position between a word character (\w) and a non-word character (\W), or the start/end of the string.
    # Example: \bcat\b matches "cat" in "The cat sat" but does not match "cat" in "tomcat".
    WORD_BOUNDARY = auto()  # \b
    NON_WORD_BOUNDARY = auto()  # \B

    # Backreferences
    # Matches the exact text that was previously captured by a capturing group ((...)). \1 refers to the first group, \2 to the second, etc.
    # Example: (\w)\1 matches any repeated character, like "oo" in "look" or "ll" in "hello".
    BACKREF = auto()  # \1, \2, etc.

    # Lookahead/Lookbehind markers
    LOOKAHEAD_POS = (
        auto()
    )  # (?= -> Password(?=.*[0-9]) checks if the password contains at least one digit. Example: "Password123" matches, "Password abc" does not but "Password abc 123" does. Asserts that the pattern inside (?=...) must follow the current position, but isn't part of the match.
    LOOKAHEAD_NEG = (
        auto()
    )  # (?! -> Password(?!.*[0-9]) checks if the password does not contain any digits. Example: "Password" matches, "Password123" and "Password abc 123" do not match. Asserts that the pattern inside (?!...) must NOT follow the current position, but isn't part of the match.
    LOOKBEHIND_POS = (
        auto()
    )  # (?<= -> (?<=abc) checks if the string contains "abc" before the current position. Example: "abcxyz" matches, "xyzabc" does not. Asserts that the pattern inside (?<=...) must precede the current position, but isn't part of the match.
    LOOKBEHIND_NEG = (
        auto()
    )  # (?<! -> (?<!abc) checks if the string does not contain "abc" before the current position. Example: "abcxyz" does not match, "xyzabc" matches. Asserts that the pattern inside (?<!...) must NOT precede the current position, but isn't part of the match.
    NON_CAPTURING = (
        auto()
    )  # (?: -> (?:http|https):// groups "http" and "https" for the | operator, but you can't reference it with \1. Doesnt capture anything.

    EOF = auto()


@dataclass
class Token:
    type: TokenType
    value: Optional[str] = None
    position: int = 0


class Lexer:
    def __init__(self, pattern: str):
        self.pattern = pattern
        self.pos = 0
        self.length = len(pattern)

    def current_char(self) -> Optional[str]:
        if self.pos < self.length:
            return self.pattern[self.pos]
        return None

    def advance(self) -> Optional[str]:
        char = self.current_char()
        self.pos += 1
        return char

    def tokenize(self) -> List[Token]:
        tokens = []

        while self.pos < self.length:
            start_pos = self.pos
            char = self.current_char()

            if char == "\\":
                token = self._handle_escape()
                if token:
                    tokens.append(token)
                continue
            elif char == "*":
                tokens.append(Token(TokenType.STAR, char, start_pos))
                self.advance()
            elif char == "+":
                tokens.append(Token(TokenType.PLUS, char, start_pos))
                self.advance()
            elif char == "?":
                tokens.append(Token(TokenType.QUESTION, char, start_pos))
                self.advance()
            elif char == "{":
                tokens.append(Token(TokenType.LBRACE, char, start_pos))
                self.advance()
            elif char == "}":
                tokens.append(Token(TokenType.RBRACE, char, start_pos))
                self.advance()
            elif char == ",":
                tokens.append(Token(TokenType.COMMA, char, start_pos))
                self.advance()
            elif char == "|":
                tokens.append(Token(TokenType.PIPE, char, start_pos))
                self.advance()
            elif char == "(":
                token = self._handle_group_start()
                tokens.append(token)
            elif char == ")":
                tokens.append(Token(TokenType.RPAREN, char, start_pos))
                self.advance()
            elif char == "[":
                tokens.append(Token(TokenType.LBRACKET, char, start_pos))
                self.advance()
            elif char == "]":
                tokens.append(Token(TokenType.RBRACKET, char, start_pos))
                self.advance()
            elif char == "^":
                tokens.append(Token(TokenType.CARET, char, start_pos))
                self.advance()
            elif char == "$":
                tokens.append(Token(TokenType.DOLLAR, char, start_pos))
                self.advance()
            elif char == ".":
                tokens.append(Token(TokenType.DOT, char, start_pos))
                self.advance()
            elif char == "-":
                tokens.append(Token(TokenType.DASH, char, start_pos))
                self.advance()
            else:
                tokens.append(Token(TokenType.CHAR, char, start_pos))
                self.advance()

        tokens.append(Token(TokenType.EOF, None, self.pos))
        return tokens

    def _handle_escape(self) -> Optional[Token]:
        start_pos = self.pos
        self.advance()

        next_char = self.current_char()
        if next_char is None:
            raise ValueError(
                f"Pattern cannot end with backslash at position {start_pos}"
            )

        if next_char == "d":
            self.advance()
            return Token(TokenType.DIGIT, r"\d", start_pos)
        elif next_char == "D":
            self.advance()
            return Token(TokenType.NON_DIGIT, r"\D", start_pos)
        elif next_char == "w":
            self.advance()
            return Token(TokenType.WORD, r"\w", start_pos)
        elif next_char == "W":
            self.advance()
            return Token(TokenType.NON_WORD, r"\W", start_pos)
        elif next_char == "s":
            self.advance()
            return Token(TokenType.WHITESPACE, r"\s", start_pos)
        elif next_char == "S":
            self.advance()
            return Token(TokenType.NON_WHITESPACE, r"\S", start_pos)
        elif next_char == "b":
            self.advance()
            return Token(TokenType.WORD_BOUNDARY, r"\b", start_pos)
        elif next_char == "B":
            self.advance()
            return Token(TokenType.NON_WORD_BOUNDARY, r"\B", start_pos)
        elif next_char.isdigit():
            num = ""
            while self.current_char() and self.current_char().isdigit():
                num += self.advance()
            return Token(TokenType.BACKREF, num, start_pos)
        elif next_char == "n":
            self.advance()
            return Token(TokenType.CHAR, "\n", start_pos)
        elif next_char == "t":
            self.advance()
            return Token(TokenType.CHAR, "\t", start_pos)
        elif next_char == "r":
            self.advance()
            return Token(TokenType.CHAR, "\r", start_pos)
        else:
            self.advance()
            return Token(TokenType.CHAR, next_char, start_pos)

    def _handle_group_start(self) -> Token:
        start_pos = self.pos
        self.advance()

        if self.current_char() == "?":
            self.advance()

            next_char = self.current_char()

            if next_char == ":":
                self.advance()
                return Token(TokenType.NON_CAPTURING, "(?:", start_pos)
            elif next_char == "=":
                self.advance()
                return Token(TokenType.LOOKAHEAD_POS, "(?=", start_pos)
            elif next_char == "!":
                self.advance()
                return Token(TokenType.LOOKAHEAD_NEG, "(?!", start_pos)
            elif next_char == "<":
                self.advance()
                look_char = self.current_char()

                if look_char == "=":
                    self.advance()
                    return Token(TokenType.LOOKBEHIND_POS, "(?<=", start_pos)
                elif look_char == "!":
                    self.advance()
                    return Token(TokenType.LOOKBEHIND_NEG, "(?<!", start_pos)
                else:
                    raise ValueError(f"Invalid group syntax at position {start_pos}")
            else:
                raise ValueError(
                    f"Unknown group modifier '?{next_char}' at position {start_pos}"
                )

        return Token(TokenType.LPAREN, "(", start_pos)
