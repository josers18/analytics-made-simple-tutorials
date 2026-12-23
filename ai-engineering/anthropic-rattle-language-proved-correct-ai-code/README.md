# What is Rattle, Anthropic's language for proving that AI-written code is correct?

> Companion code for [What is Rattle, Anthropic's language for proving that AI-written code is correct?](https://analyticsmadesimple.com/tutorials/anthropic-rattle-language-proved-correct-ai-code/) on Analytics Made Simple.

## Files

- [`snippet.rs`](./snippet.rs)

## How to run

`snippet.rs` is the Rattle example from the post. It is a fragment of a larger program, so read it rather than run it.

## What does "proved correct" mean here?

Here is a short example from the project's front page, a guide file that programmers call the README, the page you see first when you open a project on GitHub. It is the code that fetches one item from a list by its position.

```rust
#[total]
pub fn at(&self, index: usize) -> &T
    requires { index < length self.now }
    ensures { specs.IsAt self.now index result.now }
```

The "requires" line says the position must be smaller than the list's length. Because every piece of code that calls this function has to prove that before it is allowed to, the function itself never needs to check the position at run time. The README points out that this version has no bounds check at all, the usual safety test that stops a program reading past the end of a list, and it is still safe, because the proof replaces the check.

---

Full explanation: [What is Rattle, Anthropic's language for proving that AI-written code is correct?](https://analyticsmadesimple.com/tutorials/anthropic-rattle-language-proved-correct-ai-code/)
