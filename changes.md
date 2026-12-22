1. Changes Made
Backed up existing configs: Created timestamped backups of ~/.zshrc and ~/.claude/settings.json (~/.zshrc.bak.* and ~/.claude/settings.json.bak.*).
Fixed PATH for Claude Code: Added export PATH="$HOME/.local/bin:$PATH" to ~/.zshrc so claude (/Users/theradiantfruit/.local/bin/claude, version 2.1.353) is directly available in Zsh.
Configured OpenRouter environment variables in ~/.zshrc:
OPENROUTER_API_KEY (set to your provided key; not printed here)
ANTHROPIC_BASE_URL="https://openrouter.ai/api"
ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY"
ANTHROPIC_API_KEY=""
Updated default model identifiers: Replaced ~anthropic/claude-*-latest with verified OpenRouter model IDs:
ANTHROPIC_DEFAULT_OPUS_MODEL="anthropic/claude-opus-5.5"
ANTHROPIC_DEFAULT_SONNET_MODEL="anthropic/claude-sonnet-5.5"
ANTHROPIC_DEFAULT_HAIKU_MODEL="anthropic/claude-haiku-5.5"
Added claude-or helper function in ~/.zshrc to launch Claude Code with any OpenRouter model without changing your API key or base URL.
Preserved Ollama: Ollama, its downloaded models, and ~/.claude/settings.json were left intact.
2. Configuration File Locations
Zsh configuration: ~/.zshrc
Claude Code settings (unchanged): ~/.claude/settings.json
Claude Code binary: /Users/theradiantfruit/.local/bin/claude
3. Commands to Launch Claude Code

Reload your shell config first (or open a new terminal):

zsh
source ~/.zshrc

Then launch Claude Code normally:

zsh
claude

Note on OpenRouter credits: Your OpenRouter account currently has a ~3,511 max_tokens credit limit. If you hit a 402 error on default 128000 max-token requests, either add credits on OpenRouter or cap output tokens when launching:

zsh
CLAUDE_CODE_MAX_OUTPUT_TOKENS=1024 claude
4. Commands to Switch Between OpenRouter Models

Using the claude --model flag:

zsh
claude --model anthropic/claude-sonnet-5.5
claude --model anthropic/claude-opus-5.5
claude --model anthropic/claude-haiku-5.5

Or using the claude-or helper added to ~/.zshrc:

zsh
claude-or anthropic/claude-opus-5.5
5. Verification Result

Running Claude Code in an interactive Zsh session against OpenRouter (https://openrouter.ai/api) with anthropic/claude-haiku-5.5:

zsh
CLAUDE_CODE_MAX_OUTPUT_TOKENS=1024 claude -p "Reply with the exact word: OPENROUTER_VERIFIED" --model anthropic/claude-haiku-5.5

Returned:

text
OPENROUTER_VERIFIED

This confirms OpenRouter authentication, ANTHROPIC_BASE_URL routing, valid model selection, and a successful cloud response (visible in your OpenRouter Activity).

6. Instructions to Revert to Ollama
Restore your backed-up ~/.zshrc (or remove/comment out the OpenRouter ANTHROPIC_* exports in ~/.zshrc):
zsh
cp ~/.zshrc.bak.* ~/.zshrc
source ~/.zshrc
Launch Claude Code through Ollama as before:
zsh
ollama launch claude