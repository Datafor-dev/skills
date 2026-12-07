# Contributing

Issues and pull requests are welcome: a new workflow for an existing skill, a clearer output table, a pitfall you hit, or a skill for another persona.

## Add or change a skill

1. Put each skill in `skills/<name>/SKILL.md`. The folder name and the frontmatter `name` are the same: lowercase letters, digits and single hyphens, at most 64 characters.
2. Write the `description` in the third person. Say what the skill does and when to use it, with the phrases a user would type. At most 1024 characters; quote it if it contains `: ` or ` #`.
3. Keep `SKILL.md` short (about 150 lines). Move long reference material to `skills/<name>/references/` and link it from `SKILL.md`.
4. Use only the tools, parameters and prices that the hosted server publishes. The current list is in [`datafor-mcp/src/snapshot.ts`](https://github.com/Datafor-dev/datafor-mcp/blob/main/src/snapshot.ts). Every skill states the credit cost before a batch, asks before more than about 20 requests, prefers batch inputs (`queries`, `urls`, `products`), and says what to do when datafor.dev is not connected.
5. Write "datafor.dev" in lowercase.

## Check your change

```bash
python3 .github/scripts/validate.py      # frontmatter, names and JSON; CI runs the same
claude plugin validate .                 # if you have Claude Code
claude --plugin-dir .                    # try the plugin in a session without installing it
```

## Releases

`plugin.json` has no `version` on purpose: Claude Code then tracks the repository's commits, so a change on `main` reaches users without a version bump. Add an entry to [CHANGELOG.md](./CHANGELOG.md) for every user-visible change.

Cloning this repository and opening it in Claude Code also offers the root `.mcp.json` (the hosted datafor.dev server) as a project MCP server. Approving it is optional.
