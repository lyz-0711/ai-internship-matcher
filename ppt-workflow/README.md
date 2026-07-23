# 自动生成 PPT 工作流

这个项目的目标不是“套模板填字”，而是生成一份可编辑、可预览、可检查的 PowerPoint。工作流会把用户资料、模板风格、截图和素材需求拆成页面计划，再生成 PPTX 和预览图。

## 当前重点

新版工作流把“视觉表达”提升为硬性步骤：每一页都必须有明确视觉对象，不能只靠标题和短句。对八字、五行、国风小程序这类主题，页面计划会主动安排八卦、四柱、五行、祥云、印章、手机线框、架构图、流程图、数据墙等可编辑元素。

## 核心原则

- 不把整页设计图直接贴进 PPT。
- 不把 Word 长段落搬进 PPT。
- 每页必须有观点、版式、视觉对象和可编辑元素。
- 架构、流程、成果、难点优先画图，不堆文字。
- 真实截图优先；没有截图时使用可编辑手机线框兜底。
- 网络插图必须和主题相关，并保留来源信息。
- Image2 只作为视觉草图或局部素材参考，最终页面尽量拆成 PPT 元素重组。

## 工作流

```text
用户需求 / Word / PDF / 模板 / 截图
  ↓
生成页面计划：观点、短句、版式、视觉 brief、可编辑单元
  ↓
素材策略：真实截图、用户插图、联网插图、线框兜底、Image2 草图
  ↓
自动 QA：纯文字页、重复版式、缺失视觉、视觉密度不足
  ↓
生成 PPTX：文本框、形状、图表、线框、主题装饰、图片占位符
  ↓
渲染预览图：检查缩略图节奏、排版和主题氛围
  ↓
PowerPoint 打开验证
```

## 命令

设置 Python 模块路径：

```powershell
$env:PYTHONPATH="$PWD\src"
```

生成页面计划：

```powershell
& "python" -m ppt_workflow.cli plan final_exam_request.json
```

检查计划：

```powershell
& "python" -m ppt_workflow.cli audit outputs/final_exam_workflow/plans/deck_plan.json
```

直接生成 PPTX：

```powershell
& "python" -m ppt_workflow.cli generate final_exam_request.json
```

学习参考 PPT：

```powershell
& "python" -m ppt_workflow.cli learn-reference "参考文件.pptx" --output-dir outputs/reference_profile
```

该命令会输出：

- `reference_profile.json`：页数、字体、颜色、素材、视觉经验。
- `reference_text.txt`：每页文本摘要。
- `assets/`：从参考 PPT 中提取出的图片素材。
- `previews/`：参考 PPT 预览图。

## 页面计划字段

每页会包含这些关键字段：

- `title`：页面标题。
- `layout`：版式类型，例如架构图、流程图、问题解决对照页。
- `claim`：本页核心观点。
- `bullets`：短句化要点。
- `visual_object`：本页主视觉对象。
- `visual_brief`：插图、图形、截图、主题符号的生产说明。
- `editable_units`：最终 PPT 里要组合的可编辑元素。
- `asset_request`：截图、联网图片、线框占位的策略。
- `anti_template_checks`：反模板化检查项。

## 内置版式

- `cover_hero`：封面主视觉。
- `roadmap_timeline`：答辩结构时间轴。
- `split_problem_solution`：背景痛点与机会。
- `persona_cards`：用户画像卡片。
- `module_orbit`：核心功能闭环。
- `architecture_layers`：三层系统架构。
- `phone_flow`：手机线框加用户流程。
- `ui_system`：UI 色板加设计规范。
- `tech_stack_cards`：技术栈卡片。
- `issue_resolution`：问题与解决方案对照。
- `metric_wall`：成果数字墙。
- `closing_next`：总结与展望。

## 视觉组件

渲染器目前内置了一组可编辑国风组件：

- 八卦线性标记。
- 四柱卡片。
- 五行环。
- 祥云角标。
- 印章。
- 山水轮廓。
- 手机界面线框。
- 分层架构图。
- 横向流程图。
- 数据墙。

这些元素都不是整页位图，后续可以在 PowerPoint 里继续编辑、移动、改色。

## QA 规则

计划层会拒绝这些情况：

- 出现纯文字页。
- 连续三页使用同一种版式。
- 12 页以内可区分版式少于 8 种。
- 缺少页面要求的视觉对象。
- 视觉密度不足。
- 页面只有装饰元素，没有真正的图表、截图、流程、架构或指标。
- 八卦、五行、四柱等主题符号出现在不相关页面。
- 技术栈页混入无关国风贴纸。
- 同一主题符号全篇重复出现过多。

这样可以防止 PPT 重新退化成“白底标题加几行字”的模板。

## 可迁移 Skill

已沉淀为本机 Codex skill：

`%USERPROFILE%\.codex\skills\auto-ppt-workflow`

这个 skill 会在以后处理自动 PPT、PPT 工作流迁移、素材检索、排版审计、视觉 QA 时触发。它依赖 `presentations:Presentations` 做 PPTX 生成，但会额外约束素材来源、视觉 brief、装饰边界、版式多样性和预览检查。

当前工作流已经支持参考学习：

- `reference_deck`：参考 PPTX 路径。
- `reference_profile`：参考学习结果路径。
- `style_profile: chinese_navy_gold`：深蓝鎏金国风母版。

## 本地插图资产库与联网搜图

工作流现在支持从本地 PPT 模板库中学习插图资源，并沉淀成可复用资产库。后续生成 PPT 时，规划器会优先检索本地资产库，再按需联网搜索候选图，并把图片来源记录下来。

从模板学习结果构建资产库：

```powershell
$env:PYTHONPATH="$PWD\src"
& "python" -m ppt_workflow.cli build-asset-library "outputs\template_library_999_all\template_library_manifest.json" --output-dir "outputs\asset_library_999"
```

检索本地可复用插图：

```powershell
& "python" -m ppt_workflow.cli search-assets "outputs\asset_library_999\asset_manifest.json" "国风 封面 插图" --topn 8
& "python" -m ppt_workflow.cli search-assets "outputs\asset_library_999\asset_manifest.json" "技术 架构 插图" --topn 8
```

当本地资产不够时，搜索联网图片候选：

```powershell
& "python" -m ppt_workflow.cli web-image-search "八字 五行 中国风 插图" --output-dir "outputs\web_assets_bazi" --topn 8
```

请求 JSON 可加入 `asset_library_manifest` 字段，例如 `outputs/asset_library_999/asset_manifest.json`。生成页面计划时，每页会写入精简的 `asset_choices`，渲染器优先调用本地插图资源，同时保持文字、卡片、流程图、架构图、连线等主体内容为 PowerPoint 可编辑元素。
