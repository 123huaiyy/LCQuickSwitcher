# LCQuickSwitcher

LiveContainer 应用内快速切换悬浮球模块（独立 iOS `arm64` `.dylib`），用于在运行的客体应用、内置 SideStore 或 StikDebug 内切换其他应用或返回 LiveContainer 主界面。

## 功能说明

- **默认隐藏**：启动应用或游戏后悬浮球默认隐藏，不遮挡屏幕操作。
- **多种呼出方式**：支持双指双击、双指长按（0.35s）、三指轻点、侧边滑入，以及双指双击 + 侧滑组合触发（兼容先落一指再落第二指及主流全屏游戏/SwiftUI 页面）。
- **面板内设置与快速切换**：点击悬浮球展开面板，可直接切换其他已安装应用、内置 SideStore / StikDebug 或返回 LiveContainer 主界面；点击面板右上角设置图标可直接切换触发手势、尺寸、默认显隐等选项。
- **双模式兼容**：支持 LiveContainer 单任务模式与多任务（`LiveProcess`）模式，支持拖动停靠、异步图标预热与低开销手势识别。
- **低侵入独立模块**：仅链接 Apple 系统框架，不修改客体应用与游戏数据；在宿主界面仅接收虚拟窗口返回请求，不安装悬浮界面。

## 使用方式

### 方式一：直接使用三合一 ThemeMod 版
[`LiveContainer-Ultimate`](https://github.com/123huaiyy/LiveContainer-Ultimate) 的 `Ultimate-ThemeMod` 版本已内置 `LCQuickSwitcher.dylib`，可在 **设置 → 内置主题与 Mod 模块** 或悬浮面板右上角设置中开关切换器与修改触发方式。原版 `Ultimate` 不包含该模块。

### 方式二：手动导入单模块
1. 从 [Releases](https://github.com/123huaiyy/LCQuickSwitcher/releases/latest) 下载 `LCQuickSwitcher.dylib`。
2. 官方 LC 3.8.18 请导入 `Tweaks/global`，进入该目录重签并重启。旧版使用原全局目录。不要仅放在 UIAddOns。进入客体应用后默认双指双击呼出。多任务请启用 LC 多任务模式与「向 LC 注入模块」，从应用列表重新启动应用。虚拟窗口返回依赖宿主加载本模块。可见列表受 LC 共享范围限制，切换方式由目标应用的多任务设置决定。

## 从源码构建（macOS + Xcode）

```bash
bash scripts/build.sh
```

输出产物：`dist/LCQuickSwitcher.dylib` 与 `dist/SHA256SUMS.txt`。

## 许可证

[MIT License](LICENSE)
