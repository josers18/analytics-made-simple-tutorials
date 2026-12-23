// Analytics Made Simple (analyticsmadesimple.com)
// Tutorial: What is Rattle, Anthropic's language for proving that AI-written code is correct? (https://analyticsmadesimple.com/tutorials/anthropic-rattle-language-proved-correct-ai-code/)
// License: MIT

#[total]
pub fn at(&self, index: usize) -> &T
    requires { index < length self.now }
    ensures { specs.IsAt self.now index result.now }
