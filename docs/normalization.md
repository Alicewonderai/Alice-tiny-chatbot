# Input normalization

Users may type extra spaces or different letter casing. Normalization makes simple matching more predictable.

1. Trim leading and trailing whitespace.
2. Collapse repeated whitespace to one space.
3. Convert to case-folded text for case-insensitive comparisons.
4. Keep the original input available if a future feature needs to display it.

Do not remove punctuation indiscriminately if punctuation may change meaning. For a tiny command bot, explicit matching rules are easier to understand and test than pretending to understand every sentence.
