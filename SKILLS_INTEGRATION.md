# Skills Repository Integration

## Ownership

- `chatgpt-core` owns the general task lifecycle, orchestration rules, capability model, loading protocol and global outcomes.
- `chatgpt-skills` owns task-specific Skills, Profiles, Workflows, semantic routing and module metadata.
- ChatGPT tools and Connectors remain platform-provided operation providers.

Canonical module repository: https://github.com/braintimebox/chatgpt-skills

## Integration contract

1. Core identifies the user outcome before selecting a Skill or tool.
2. Core consults the Skills repository's semantic route map.
3. Core loads the complete selected module and mandatory dependencies before applying it.
4. Core independently evaluates which exposed tools can perform required operations.
5. A Skill method and Connector operation are complementary; a convenient direct tool call must not silently bypass a required Skill.
6. External Skill/app discovery or installation is a separate task. Writing a Markdown Skill file does not install or activate a ChatGPT capability.
7. Changes to either repository must preserve clear ownership and avoid duplicated normative rules.

## Version compatibility

A future release manifest must declare the compatible Skills repository release or commit. Until that manifest exists, compatibility is **UNVERIFIED**. Do not assume latest main branches form a tested pair.
