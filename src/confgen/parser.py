"""Parsing of configuration text with Lark."""
import copy

from lark import Lark, Transformer  
from lark.exceptions import UnexpectedInput, VisitError

from confgen.errors import ConfigError
from confgen.evaluator import Op, evaluate
from confgen.grammar import GRAMMAR

_PARSER = Lark(GRAMMAR, parser="lalr")


class ConfigTransformer(Transformer):
    """Turns the parse tree into a dictionary of constants."""

    def __init__(self):
        """Create a transformer with an empty constant table."""
        super().__init__()
        self.constants = {}

    def NUMBER(self, token):
        """Convert a number token to int."""
        return int(token)

    def PLUS(self, token):
        """Convert the addition token to an operation."""
        return Op(str(token))

    def MOD(self, token):
        """Convert the mod() token to an operation."""
        return Op(str(token))

    def SORT(self, token):
        """Convert the sort() token to an operation."""
        return Op(str(token))

    def array(self, items):
        """Build an array value."""
        return list(items)

    def item_name(self, children):
        """Resolve a constant used inside an expression."""
        name = str(children[0])
        if name not in self.constants:
            raise ConfigError(f"Undefined constant: {name}")
        return copy.deepcopy(self.constants[name])

    def evaluation(self, items):
        """Evaluate a postfix constant expression."""
        return evaluate(items)

    def declaration(self, children):
        """Store a constant declaration."""
        name, value = children
        self.constants[str(name)] = value

    def start(self, _declarations):
        """Return all declared constants."""
        return self.constants


def _syntax_message(error):
    """Build a readable message for a syntax error."""
    line = getattr(error, "line", None)
    column = getattr(error, "column", None)
    return f"Syntax error at line {line}, column {column}"


def parse_text(text):
    """Parse configuration text and return a dict of constants."""
    try:
        tree = _PARSER.parse(text)
        return ConfigTransformer().transform(tree)
    except UnexpectedInput as error:
        raise ConfigError(_syntax_message(error)) from error
    except VisitError as error:
        raise error.orig_exc from error
