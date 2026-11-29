# Veo for Kimi Code

<img src="https://cdn.acedata.cloud/8nxyy9.jpg" width="64" height="64" alt="Veo" />

Create Veo videos from text or frames and retrieve the original task. [简体中文](readme/README_zh_Hans.md)

## Install in Kimi Code

Use Kimi Code CLI 2.8.1 and install [uv](https://docs.astral.sh/uv/getting-started/installation/) so `uvx` is on PATH. Open a reviewed checkout in Kimi and run:

```text
/plugins install /absolute/path/to/VeoKimiCode
```

Review and accept Kimi's plugin trust prompt, then run `/reload`. For a source preview from Kimi, use `/plugins install https://github.com/AceDataCloud/VeoKimiCode/tree/feat/native-veo-plugin-20261130`. The [candidate marketplace](docs/marketplace-candidate.json) uses the same source branch.

The extension starts the pinned local package `mcp-veo==2026.11.27.0`. Set `ACEDATACLOUD_API_TOKEN` in the environment that starts Kimi, using your raw [application API key](https://platform.acedata.cloud/console/applications). For a restricted key, allow `/veo/videos` and `/veo/tasks` for these operations. Keep your key out of prompts and shared files.

## Find and use the tools

Run `/plugins info veo-by-ace` to inspect the installed plugin and use `/mcp` to check its server. The manifest enables `veo_list_models`, `veo_text_to_video`, `veo_image_to_video`, `veo_get_task`.

Run `/veo-by-ace:check` for the reference tools. Run `/veo-by-ace:status TASK_ID` to retrieve an existing task. Generation and edits can use service credits. Use the same task ID for retrieval after submitting a text or frame-based video.

[Official Kimi custom plugin guide](https://moonshotai.github.io/kimi-code/en/customization/plugins) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.AceDataCloud%2Fmcp-veo/versions/latest)
