# Mac Free Tools

[中文](#中文) · [English](#english) · [历史版本 / All releases](https://github.com/breezedeus/mac-free-tools/releases)

| 应用 · App | macOS | 免费下载 · Free download |
| :--- | :--- | :--- |
| <img src="assets/framememo.png" width="32" alt="" align="middle"> **[帧记 FrameMemo](https://framememo.breezedeus.com/)** | 15+ | [v0.3.2 Preview · ZIP][memo] |
| <img src="assets/framepdf.png" width="32" alt="" align="middle"> **[帧阅 FramePDF](https://p2t.breezedeus.com/tools/framepdf)** | 14+ | [v0.8.2 · ZIP][pdf] |

## 中文

### 帧记 · 把屏幕上的内容变成可搜索的笔记

开会时，主讲人正要翻页，你还没抄完要点。按 **⌃⌘3** 框住幻灯片。帧记会在 Mac 上识别文字，放进一张悬浮笔记。你可以直接改字、补一句自己的想法，再接着听。

![会议幻灯片旁的帧记悬浮笔记](assets/framememo-preview.jpg)

- **想保留原图？** 按 **⌃⌘2** 截下图表，和文字放在一起。只想随手写两句，按 **⌥ 空格** 就能唤出笔记。
- **只记得会上说过的一句话？** 在笔记里插入录音，转写完成后就能按关键词找到那段话，点开重听。
- **想换个编辑器？** 笔记是本地 Markdown 文件，图片和录音保存在同一个资料库里。也可以通过 iCloud Drive 在多台 Mac 间同步。

[帧记官网](https://framememo.breezedeus.com/) · [下载 Preview 版][memo] · [更新说明与校验文件][memo-notes]

### 帧阅 · 把读论文时的思路留在原文旁边

读到一张值得细看的图，页边却写不下推导过程。按 **⇧⌘N** 在这页后面插入空白页，用 **⌘V** 粘贴图表截图，再加上文字和箭头。下次翻到这里，原文和思路就在前后两页。

![帧阅选词工具栏](assets/framepdf-preview.png)

*帧阅界面示意图*

- **对照新旧两稿。** 并排打开两份 PDF，让两边同步滚动。两稿页码错开时，关掉联动，各自翻到要看的段落。
- **读外文资料。** 选中一句话就能翻译、朗读或高亮。按 **⇧⌘F** 可以同时搜索所有已打开的 PDF。
- **整理读书笔记。** 按颜色或页码筛出重点，把高亮原文和批注导出成 Markdown。分享文档前，还可以合并页面、编辑目录，另存压缩或加密副本。

[帧阅官网](https://p2t.breezedeus.com/tools/framepdf) · [下载帧阅][pdf] · [更新说明与校验文件][pdf-notes]

### 安装前请看

两款应用均支持 Apple 芯片和 Intel Mac。下载 ZIP，解压后将应用拖入「应用程序」文件夹。

- 帧记 Preview 版启用了本地诊断日志。
- 帧阅 v0.8.2 使用临时签名，未经 Apple 公证。整页和全文翻译需要 macOS 15 或更高版本及相应语言包。

---

## English

### FrameMemo · Turn screen captures into searchable notes

The presenter is about to change slides, and you’re still copying the first bullet. Press **Control–Command–3** and drag over the slide. FrameMemo recognizes the text on your Mac and puts it in a floating note. Edit a line, add your own take, and get back to listening.

![A floating FrameMemo note beside a presentation](assets/framememo-preview.jpg)

- **Keep the diagram, too.** Press **Control–Command–2** to capture an image alongside your notes. For a quick thought, **Option–Space** brings up a note wherever you are.
- **Find a quote by the words you remember.** Record audio inside a note. Once it’s transcribed, search for a phrase and play back the original recording.
- **Use your favorite editor.** Notes live on your Mac as Markdown files, with images and audio in the same library. You can sync the library across Macs using iCloud Drive.

[FrameMemo website](https://framememo.breezedeus.com/) · [Download Preview][memo] · [Release notes and checksum][memo-notes]

### FramePDF · Keep your thinking next to the paper

Sometimes a margin is too narrow to work through a figure. Press **Shift–Command–N** to insert a blank page right after it. Paste a screenshot with **Command–V**, then add text and arrows. The next time you open the paper, your reasoning is one page away from the figure.

![FramePDF text selection toolbar](assets/framepdf-preview.png)

*FramePDF interface illustration*

- **Compare drafts.** Open two PDFs side by side and scroll them together. Turn off linked scrolling when the same section lands on different pages.
- **Read across languages.** Select a sentence to translate it, hear it aloud, or highlight it. Press **Shift–Command–F** to search every PDF you have open.
- **Collect your highlights.** Filter by color or page and export passages and notes to Markdown. Before sharing, merge PDFs, edit the outline, or save a compressed or password-protected copy.

[FramePDF website](https://p2t.breezedeus.com/tools/framepdf) · [Download FramePDF][pdf] · [Release notes and checksum][pdf-notes]

### Before you install

Both apps run on Apple silicon and Intel Macs. Unzip the download and drag the app into Applications.

- FrameMemo Preview has local diagnostic logging enabled.
- FramePDF v0.8.2 is ad hoc signed and has not been notarized by Apple. Page and document translation require macOS 15 or later and the relevant language packs.

---

本仓库仅分发应用和校验文件，不含应用源码。<br>
This repository distributes app builds and checksums only. App source code is not included.

[memo]: https://github.com/breezedeus/mac-free-tools/releases/download/framememo-v0.3.2/FrameMemo-0.3.2-universal-preview.zip
[pdf]: https://github.com/breezedeus/mac-free-tools/releases/download/framepdf-v0.8.2/FramePDF-v0.8.2-macOS.zip
[memo-notes]: https://github.com/breezedeus/mac-free-tools/releases/tag/framememo-v0.3.2
[pdf-notes]: https://github.com/breezedeus/mac-free-tools/releases/tag/framepdf-v0.8.2
