# macOS 自动更新

应用会读取自己的签名清单，从本仓库的 GitHub Releases 下载 DMG。首次使用请从[首页](../README.md)安装支持自动更新的版本。

| 应用 | 清单 | 首个支持更新的版本 |
| --- | --- | --- |
| 帧拾 | [frameshot.xml](frameshot.xml) | 0.2.4 |
| 帧记 | [framememo.xml](framememo.xml) | 0.3.5 |
| 帧记 Preview | [framememo-preview.xml](framememo-preview.xml) | 0.3.5 |
| 帧阅 | [framepdf.xml](framepdf.xml) | 0.8.3 |

帧记的两种版本使用独立密钥。首次发布普通版前，其清单为空。Preview 版启用本地诊断日志。

## 维护发布

在签名 Mac 上同步本仓库的 main 分支，按应用仓库的说明运行发布命令。帧记和帧阅通过本仓库的 `scripts/publish-update.py` 校验 Developer ID、双架构、内置公钥、版本和 DMG 校验值，生成 Sparkle 签名。默认仅做本地验证。指定 `--publish` 时会创建公开 Release，核对远端附件摘要后在同一次提交中更新清单和首页。请保留签名机钥匙串中的密钥和原始 DMG，以便重试。

清单签名覆盖文件内容，手工编辑或格式化 XML 后需要重新签名。帧拾沿用独立的发布脚本。
