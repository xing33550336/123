# 🛸 NOVA 星舰控制台

一个科幻主题的 **Streamlit** 交互式应用，模拟星舰舰桥操作台。界面采用赛博霓虹风格（Orbitron 字体、青紫辉光、动态星空渐变背景），依赖使用 [uv](https://github.com/astral-sh/uv) 管理。

## ✨ 功能特性

- **舰桥控制台**：在侧边栏选择星舰型号、调节曲速因子、护盾功率、生命维持与 AI 人格
- **引擎点火自检**：一键触发带进度条的系统启动动画
- **实时数据面板**：曲速因子、护盾完整度、反物质储量、船员生命体征等指标卡
- **传感器阵列**：动态波形图展示引力波、中微子流、曲速尾迹
- **星图导航**：地图可视化附近星域坐标
- **AI 通讯**：与舰载 AI（守护者 / 探索者 / 战术者三种人格）对话交互

## 📦 环境要求

- [uv](https://docs.astral.sh/uv/)（用于依赖与虚拟环境管理）
- Python >= 3.8（uv 会自动准备）

## 🚀 使用方法

### 1. 克隆仓库

```bash
git clone https://github.com/xing33550336/123.git
cd 123
```

### 2. 安装依赖

uv 会根据 `pyproject.toml` 与 `uv.lock` 自动创建虚拟环境并安装依赖：

```bash
uv sync
```

### 3. 启动应用

```bash
uv run streamlit run app.py
```

启动后浏览器会自动打开 `http://localhost:8501`，如未自动打开，可手动访问该地址。

### 4. 停止应用

在运行的终端中按 `Ctrl + C` 即可停止。

## 🗂 项目结构

```
.
├── app.py            # 主应用：科幻星舰控制台
├── main.py           # uv 初始化生成的入口示例
├── pyproject.toml    # 项目元信息与依赖声明
├── uv.lock           # 锁定的依赖版本
├── .python-version   # 指定 Python 版本
└── README.md         # 项目说明
```

## 🛠 常用命令

| 操作           | 命令                              |
| -------------- | --------------------------------- |
| 安装/同步依赖  | `uv sync`                         |
| 添加新依赖     | `uv add <包名>`                   |
| 移除依赖       | `uv remove <包名>`                |
| 运行应用       | `uv run streamlit run app.py`     |
| 指定端口运行   | `uv run streamlit run app.py --server.port 8600` |

## 📄 许可证

本项目仅供学习与演示使用。
