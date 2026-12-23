# hybrid-3d-lesson

Skill shared by Prof. Shuyi Wang to generate science teaching video using GPT Astra.

为能拆解、转动或逐步演示的对象制作带旁白的三维科普短片，按需组合 Blender 与 Three.js。适用于原理讲解、机构运动、几何和玩具教学。纯音频配画、通用剪辑、只需静态插图时不要用这个技能。

## 安装

把 `hybrid-3d-lesson` 整个目录复制到代理的 skills 目录，目录名与 `SKILL.md` 里的 `name` 保持一致：

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -R hybrid-3d-lesson ~/.claude/skills/

# Codex 及其他读取 ~/.agents/skills 的代理
mkdir -p ~/.agents/skills
cp -R hybrid-3d-lesson ~/.agents/skills/

# Cursor
mkdir -p ~/.cursor/skills
cp -R hybrid-3d-lesson ~/.cursor/skills/
```

项目内安装时，放到该项目的 skills 目录，例如 `.claude/skills/hybrid-3d-lesson`。

## 目录

| 路径 | 作用 |
| --- | --- |
| `hybrid-3d-lesson/SKILL.md` | 技能正文：工具分工、运动状态、旁白节奏、导出与验片 |
| `hybrid-3d-lesson/references/cube.md` | 《魔方的来历》镜头实例 |
| `hybrid-3d-lesson/scripts/cross.py` | 魔方白十字一例的几何自检，只依赖 Python 3 标准库 |

## 自检

```bash
python3 hybrid-3d-lesson/scripts/cross.py
```

通过时打印：

```text
PASS: white alone is insufficient. All four side colors now match.
```

脚本只检查「白色都在底面，侧色仍可能错位」这一例，不能代替成片验收。成片仍要按 `SKILL.md` 用 ffprobe 核对帧率、尺寸和音视频时长，并回听人名、数字和多音字。

## 使用时交给代理的信息

- 要观察的部件，以及操作前后怎样区分对错
- 旁白或音轨（用你提供或已授权的素材）
- 是否已有 Blender / Three.js 工程；没有则从可单独重渲的短段做起

片长、风格和分镜随题目定。先低分辨率试渲染含转动、停顿、结果的一镜，抽看动作前、中、后，再跑全片。
