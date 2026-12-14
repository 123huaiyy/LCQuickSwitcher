# LCQuickSwitcher

LiveContainer 应用内快速切换悬浮球模块（独立 iOS `arm64` `.dylib`），用于在运行的客体应用、内置 SideStore 或 StikDebug 内切换其他应用或返回 LiveContainer 主界面。

## 功能说明

- **默认隐藏**：启动应用或游戏后悬浮球默认隐藏，不遮挡屏幕操作。
- **手势呼出与隐藏**：在屏幕任意位置 **双指双击** 即可显示或隐藏悬浮球（适配先落一指再落第二指的双指操作，兼容全屏游戏与 SwiftUI 页面；另可在设置中切换侧边滑动或默认显示）。
- **应用列表与快速返回**：点击悬浮球展开面板，可直接点击切换到其他已安装应用、内置 SideStore / StikDebug，或点击 **返回 LiveContainer 主界面**。
- **双模式兼容**：支持 LiveContainer 单任务模式与多任务（`LiveProcess`）模式，支持拖动贴边停靠与横竖屏比例记忆。
- **低侵入独立模块**：仅链接 Apple 系统框架，不修改客体应用与游戏数据；在 LiveContainer 宿主界面加载时自动跳过。

## 使用方式

### 方式一：直接使用三合一 ThemeMod 版
[`LiveContainer-Ultimate`](https://github.com/123huaiyy/LiveContainer-Ultimate) 的 `Ultimate-ThemeMod` 版本已内置 `LCQuickSwitcher.dylib`，可在 **设置 → 内置主题与 Mod 模块** 中开关切换器或选择触发方式。原版 `Ultimate` 不包含该模块。

### 方式二：手动导入单模块
1. 从 [Releases](https://github.com/123huaiyy/LCQuickSwitcher/releases/latest) 下载 `LCQuickSwitcher.dylib`。
2. 在 LiveContainer 中导入至 `Tweaks`（全局注入模块）即可在客体应用内生效。

## 从源码构建（macOS + Xcode）

```bash
bash scripts/build.sh
```

输出产物：`dist/LCQuickSwitcher.dylib` 与 `dist/SHA256SUMS.txt`。

## 许可证

[MIT License](LICENSE)
