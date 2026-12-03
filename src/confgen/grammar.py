"""Lark grammar of the educational configuration language."""

GRAMMAR = r"""
start: declaration*
declaration: NAME ":=" value ";"
?value: NUMBER
      | array
      | evaluation
array: "<<" (value ("," value)*)? ">>"
evaluation: "^[" item+ "]"
?item: NUMBER
     | array
     | NAME -> item_name
     | PLUS
     | MOD
     | SORT

PLUS: "+"
MOD.2: "mod()"
SORT.2: "sort()"
NUMBER.2: /[+-]?\d+/
NAME: /[a-zA-Z]+/

LINE_COMMENT.3: /(?<![^\n])C(?![ \t]*:=)(?:[ \t][^\n]*)?(?=\n|$)/
BLOCK_COMMENT.3: /\{-[\s\S]*?-\}/

%import common.WS
%ignore WS
%ignore LINE_COMMENT
%ignore BLOCK_COMMENT
"""