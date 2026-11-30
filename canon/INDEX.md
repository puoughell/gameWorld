# 事实路由

正文在 Notion。本文件只回答「这次该打开哪一页」。人物、章节和本地文件的清单在 `canon/entities.md`。

## 所有权

| 事实 | 负责人 | 打开方式 |
| --- | --- | --- |
| 已有设定稿的角色外观 | [角色设定稿](https://app.notion.com/p/425cd19f75dc817ab8e8cd06b7c7b84c) | 只取该角色的表格和共用制服。画面以本页为准 |
| 生成设定稿用的原始参考图 | [角色素材页](https://app.notion.com/p/421cd19f75dc805b8e92e44c75797a78) | 只在更换参考底图时打开。素材页不单独当外观结论 |
| 年龄、性格、身份、关系、家庭 | [角色设定](https://app.notion.com/p/412cd19f75dc8128a2e1ed232808575b) 下该人物自己的页 | 按 `entities.md` 的链接打开 |
| 学院故事的情节、章节、大纲人物表 | [故事大纲](https://app.notion.com/p/421cd19f75dc80178336fc879df68bb3) 及子页 | 写第几章时再打开那一章 |
| 玩家与游戏主线 | [主线剧情](https://app.notion.com/p/412cd19f75dc81bf8112ddf91f983b0a) | 与故事大纲分开，不合并 |
| 国家、时代、公开历史 | [世界观设定书](https://app.notion.com/p/40ecd19f75dc8030a892e392ade981c4) | 只取任务问到的那一节。隐藏设定只在任务点名时打开 |
| 维斯兰制度、教会、赛事社会 | [维斯兰共和国设定书](https://app.notion.com/p/410cd19f75dc81079ccbe3f0dcb71a3a) | 制度案例再进 [公共性福利责任制度](https://app.notion.com/p/40ecd19f75dc80d983fad3cf50578778) 的子页目录 |
| 种族身体与斗士玩法 | [自定义斗士玩法设计](https://app.notion.com/p/410cd19f75dc80b2a944ebcc96ea6387) | 做战斗规则时打开 |
| 奥尔登奢华赛事 | [BEAUTY MARIA](https://app.notion.com/p/41bcd19f75dc814985b0c94404ee01cc) | 任务点名该赛事时打开 |
| 斗士模型、装备、动作里程碑 | [第一里程碑](https://app.notion.com/p/416cd19f75dc8153b030c2d167df5fc2) | 配合 `asset-register.csv` 和本地 blend |
| 文件来源与许可 | `asset-register.csv` | 第三方和参考模型以此登记为准 |

故事正文、小故事和章节散文不能改写上表里的负责人。新事实先进入事实补丁，确认后再写回上表对应的那一页。

## 任务打开哪些页

写故事章节：故事大纲、这一章、被点名者在设定稿里的段落（若有卡片）、这些人的人物页（若有链接）、大纲人物表里该人的那一行。

出图或改设定图：角色设定稿的对应段落，以及 `assets/characters/settei/<id>/` 里的文件。素材页只在要换参考底图时打开。

改人物身份：该人物页。没有人物页就停下来，补丁里提议新建，不把身份写进设定稿。

改世界或国家：世界观设定书或维斯兰设定书里问到的那一节。不打开故事章节。

做模型、装备、动作：第一里程碑、`asset-register.csv`、本地 blend。若该角色有设定稿，外观仍以设定稿为准。

## 两条故事线

- 学院章节走故事大纲。目前子页只有 [第一章 · 配对](https://app.notion.com/p/422cd19f75dc81d2b193d23c85e97f88)。
- 玩家与游戏主线走主线剧情。
- 大纲内的节，按标题跳，不整页当资料库抄进仓库：故事走向、人物、格斗开端、初相识、逐渐成长、社团训练、初露锋芒、生涯初赛、沉淀、重返赛场、广结义士、江湖、赛前一夜、复仇夺冠、尚未展开。

## 设定稿已核对的共用外观

核对日 2026-11-28。页面最后编辑 2026-11-27。三人共用学院制服：灰色单排扣西装外套（平驳领、两粒金扣、下摆两侧翻盖口袋、袖口三粒金扣）、白色尖领衬衫、酒红窄领带、深灰百褶短裙（膝上）、棕色便士乐福鞋。个人差异在 `entities.md` 的卡片里。

## 本地素材

| 用途 | 路径 |
| --- | --- |
| 三人设定图 | `assets/characters/settei/<id>/` |
| 共用拓扑斗士 | `assets/characters/fighter/Fighter_SharedTopology.blend` |
| CC0 人体基模 | `third_party/human-base-meshes/human_base_meshes__body-realistic-male.blend` |
| 许可登记 | `asset-register.csv` |

商业参考模型留在本机 `reference/lol_character/`，不进 Git。登记见 `asset-register.csv`。

## 目录差量入口

每次开工按 `AGENTS.md` 重拉这两页的标题，对照 `entities.md`：

- 角色目录：https://app.notion.com/p/412cd19f75dc8128a2e1ed232808575b
- 故事大纲：https://app.notion.com/p/421cd19f75dc80178336fc879df68bb3
