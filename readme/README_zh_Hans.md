# 在 Kimi Code 中使用 Veo

从文本或首尾帧生成 Veo 视频，并查询原任务。

使用 Kimi Code CLI 2.8.1 并安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)。本地审阅源码后，在 Kimi 中运行：

```text
/plugins install /absolute/path/to/VeoKimiCode
```

确认信任提示，然后运行 `/reload`。也可在 Kimi 中使用 `/plugins install https://github.com/AceDataCloud/VeoKimiCode/tree/feat/native-veo-plugin-20261130` 预览候选分支。[候选目录](../docs/marketplace-candidate.json)使用相同来源。

在启动 Kimi 的环境中设置 `ACEDATACLOUD_API_TOKEN`，填入 [应用 API Key](https://platform.acedata.cloud/console/applications) 的原始值。如果限制了 API，请为这些操作允许 `/veo/videos` 和 `/veo/tasks`。

运行 `/plugins info veo-by-ace` 查看插件，使用 `/mcp` 检查服务器。`/veo-by-ace:check` 可读取参考信息。使用 `/veo-by-ace:status TASK_ID` 查询现有任务。生成或编辑会使用服务额度。

[英文指南](../README.md) · [Kimi 插件文档](https://moonshotai.github.io/kimi-code/en/customization/plugins)
