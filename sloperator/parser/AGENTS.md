# Parser Conventions

- **One method per grammar rule.** Name each `Parser` method after the rule it
  parses (`logic_or`, `logic_and`, `equality`, `comparison`, `term`, `factor`,
  `unary`, `call`, `primary`, `var_decl`, `if_stmt`, ...). Keep the precedence
  cascade from `docs/spec.md`; helpers such as `match`, `check`, `advance`,
  `expect`, `error`, and `terminator` are not grammar rules.

- **Syntax errors must describe the token that was found.** Raise through
  `self.expect(...)` or `self.error(token, message)` so diagnostics end with
  `, found '<lexeme>'` or `, but reached end of file`. Do not raise
  `SlopSyntaxError` directly for an unexpected token; reserve direct raises for
  context checks with no expected token (duplicate parameter, `ship` outside a
  `clanker`, top-level-only `clanker`), and still pass the token's line.

```python
self.expect(TokenType.RIGHT_PAREN, "expected ')' after arguments")
# SlopLang syntax error at line N: expected ')' after arguments, found '✨'
```
