---
name: character-settei
description: >
  从角色素材页上的肖像，分四阶段生成成年女性的学院制服设定图：肖像三视图、
  站立全身照、全身三视图、正座三视图。进度、外观、服饰、路径和链接写在
  assets/characters/settei/<id>/pipeline.json，可以换会话接着做。每一阶段等人选定
  之后才保存。Use when the user runs /character-settei, or asks to 从肖像生成设定图,
  肖像三视图, 全身照, 全身三视图, 正座三视图, 身材模版.
metadata:
  short-description: "从肖像分阶段生成设定图，可跨会话续跑"
---

# 从肖像生成设定图

出图前先读 `imagine`（`image_edit` 的用法）和 `game-assets` 的 `characters.md`（一张图里出齐三视图）。路径、阶段顺序、可写字段以本技能的脚本为准，不要在对话里另记一份。

脚本用仓库里的路径运行：`.grok/skills/character-settei/scripts/examples.py` 和同目录的 `pipeline.py`。

## 开工先看进度

1. 跑 `pipeline.py list`。用户没点名角色时，有未完成的就问继续哪一个。不要另开一份。
2. 已有进度：跑 `pipeline.py show --id <id>`，从 `current` 接着做。候选图在角色目录的 `candidates/` 里，不在会话图片目录里找。
3. 新角色：问一个和 `canon/entities.md` 同样的短 id（已有的用已有 id）。显示名用 `pipeline.py set --id <id> name <显示名>`。然后 `pipeline.py init --id <id> --name <显示名>`。
4. 读 `canon/pages.md` 里 `materials`（角色素材页）和 `settei`（角色设定稿）两行，把链接写入 `links.materials`、`links.settei`。正文不要抄进仓库。角色设定和小故事不作为外观依据。

年龄只认故事大纲那一句：出场人物均已满二十一岁。学院制服是服装。肖像或用户要求指向未成年人时停下来，不生成。这句不写进别的页面。

## 人确认才算数

每个阶段默认出 3 张候选。每张生成后立刻 `pipeline.py keep`，再给用户看。用户指定一张之前，不跑 `save`，也不进入下一阶段。

用户在同一条消息里已经选定并要求继续：先 `save`，再生成下一阶段，然后再次停住。

重选已确认的图：用户同意后 `save --replace`。后一阶段会标成 `stale`，按顺序重做。不要删掉旧文件。

生成被安全拦截时停下来，照实说明，不要改写提示词去绕过。

## 素材页肖像

用页面链接打开素材页（Notion fetch，`include_file_urls` 为真）。用户指出哪一张肖像，就下载那一张，存到 `assets/characters/settei/<id>/source-portrait.<ext>`。

然后写入：

- `source.portrait`：本地路径
- `links.portrait`：页面里的 `notion-file-block://` 稳定引用。不写会过期的签名下载地址

看这张肖像，只把画面里确认得了的写进外观字段：头发、五官、眼睛、耳饰、痕迹、腿部的袜。字段名跑 `pipeline.py keys`。看不清的留空，空就是未记载，不要补。

## 示例和出图

`examples.py` 无参数列出全部示例，`examples.py <阶段名>` 只印一张。`uniform` 是学院制服参考，不是某一个阶段。

一律 `image_edit`。身份来自该角色的肖像和已确认的图，不从身材模版的脸上取。提示词按 `imagine` 写成两三句到五句，包含下面列出的可见内容，并写明是成年女性、学院制服。三视图做成一张图：正面、右侧面、背面，同一比例，同一浅色背景。侧面是正侧面。

出图后用读图看回来：脸和头发是否还是这个人，三视图是不是真的转过去了，裙长是否跟上了该阶段示例。一个视图错了，只对那一处改一次，然后仍然等人选。

### portrait_3view

参考：`source.portrait`、该阶段示例、`uniform`。横构图（16:9）。胸像三视图，穿上学院制服：灰西装、白衬衫、酒红领带。保持肖像上的脸和头发。

保存名由脚本决定（`portrait-3view`）。

### 校服标准模版

`examples.py` 的 `uniform` 是 `assets/characters/template/school_uniform_standard.png`：无脸人台，正面全身，浅灰底。炭灰西装、白衬衫、酒红领带、深灰百褶短裙、不透肤的棉质白中筒袜、棕色乐福鞋。杂志扫描 `school_uniform.jpeg` 只留作来源，不拿去生图。

### 身材模版

全身照之前跑 `pipeline.py list-templates`。`accepted` 里已有的直接复用。缺的按这五个名字补。都是无脸人台，同一套校服，同一站姿，同一浅灰底，只改轮廓：

- `X`：肩和髋同宽，腰收进
- `A`：肩窄，髋和大腿更宽
- `O`：腰腹更圆，腿比腰窄
- `H`：肩、腰、髋几乎同宽
- `V`：肩比髋宽，大腿更细

人台没有脸，不把脸带到角色上。候选用 `pipeline.py keep-template --name <名字> --src <图>`。用户点头后 `pipeline.py save-template --name <名字> --src <图>`。

用户指定身材时，把原话写入 `body.request`，把选用的模版路径写入 `body.template`。没有模版路径，脚本不让保存全身及之后的阶段。

### fullbody

参考：已确认的肖像三视图、`body.template`、全身照示例、`uniform`。竖构图（2:3）。这个人的脸和头发，模版的身材，示例的站姿和裙长，校服标准模版的衣服。百褶裙尽量短，裙摆在大腿上段。袜和鞋：用户或肖像里已经写明的用已写明的，并记入 `appearance.legs` 或 `costume.notes`；还没写明的跟校服标准模版，同时把这句记进状态。

### fullbody_3view

参考：已确认的全身照、该阶段示例。横构图（16:9）。同一个人、同一身材、同一套制服，裙长与全身照一致。背面因为裙短，露出臀部下沿，和示例一样。

### seiza_3view

参考：已确认的全身照、该阶段示例。横构图（16:9）。正座跪坐。正面双手叠放在膝上。背面突出臀部的圆润，和示例一样。脚上的袜和鞋沿用状态里已记下的那句。

## 保存

```bash
python pipeline.py keep --id <id> --stage <阶段> --src <候选图>
python pipeline.py save --id <id> --stage <阶段> --src <用户选定的图>
```

`save` 把图复制到 `assets/characters/settei/<id>/`，并把该阶段标成 `confirmed`。正式文件名、候选目录、进度字段都由脚本写。不要手改 `pipeline.json`。

`current` 变成 `done` 后，四张正式图都在。按 `AGENTS.md` 交卷节起草事实补丁，状态停在待确认。用户同意写设定稿的同一轮：只把文件名和画面里确认得了的外观句写进角色设定稿；`canon/entities.md` 里该角色已有卡片就改外观行和文件行，没有卡片就补一张只有这些外观和文件的卡片。不改角色设定，不改小故事，不把身份写进设定稿。外观的负责人已经是角色设定稿，`canon/INDEX.md` 不用为这个新加所有权行。

进度文件是工作记忆，不是事实。里面的句子在写上设定稿之前，口头转述时标成未确认。
