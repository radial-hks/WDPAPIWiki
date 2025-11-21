# Web 视频播放器 (VideoUI)

**VideoUI** 是基于浏览器原生 DOM（HTML5 `<video>` 标签）渲染的视频播放组件。它悬浮于 3D 场景之上，适用于播放 MP4 格式的监控视频、宣传片或操作演示。

### 1. 特性说明

| 特性 | 说明 |
| :--- | :--- |
| **渲染方式** | 基于 Web 浏览器渲染，不依赖 UE 3D 引擎。 |
| **格式限制** | 仅支持浏览器原生支持的格式（通常为 **MP4**）。**不支持** `daas://` 协议地址。 |
| **定位方式** | **屏幕坐标定位**（HUD）。位置固定在屏幕上，不会跟随 3D 场景镜头移动或旋转。 |
| **优点** | 视频清晰度高，不受 3D 场景抗锯齿影响；支持浏览器原生的控件（进度条、音量等）。 |

---

### 2. 代码示例

```javascript
// 1. 创建 VideoUI 配置对象
const videoUI = new App.VideoUI({
  "videoUIContent": {
    "src": "http://wdpapi.51aes.com/doc-static/video/sample.mp4", // 视频地址 (MP4)
    "autoplay": true,  // 自动播放
    "controls": true,  // 显示原生控制条
    "loop": true,      // 循环播放
    "muted": false,    // 是否静音 (注: 某些浏览器限制非静音自动播放)
    "preload": "auto"  // 预加载策略
  },
  "windowStyle": {
    // CSS 样式对象，直接作用于视频容器
    "width": "400px",
    "height": "300px",
    "position": "absolute",
    "left": "500px",        // 距离屏幕左侧
    "top": "200px",         // 距离屏幕顶部
    "zIndex": "1000",       // 层级
    "background": "none"    // 背景
  }
});

// 2. 添加到组件管理器
const res = await App.Component.VideoUI.Add([videoUI]);
console.log(res);
```

---

### 3. 参数详解

#### 构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **videoUIContent** | Object | 是 | 视频内容配置 |
| &nbsp;&nbsp;*.src* | String | 是 | 视频 URL (推荐 MP4) |
| &nbsp;&nbsp;*.autoplay* | Boolean | 否 | 是否自动播放 |
| &nbsp;&nbsp;*.controls* | Boolean | 否 | 是否显示播放控件 |
| &nbsp;&nbsp;*.loop* | Boolean | 否 | 是否循环播放 |
| &nbsp;&nbsp;*.muted* | Boolean | 否 | 是否静音 |
| **windowStyle** | Object | 是 | **CSS 样式对象**。<br>支持标准的 CSS 属性（如 `width`, `height`, `left`, `top`, `zIndex` 等），用于控制视频窗口在屏幕上的位置和大小。 |

---

### 4. 静态管理函数 (Static Methods)

通过 `App.Component.VideoUI` 命名空间调用的全局管理方法。

#### `Add([object])`
*   **用途**：添加已实例化的 VideoUI 对象。
*   **参数**：`Array<App.VideoUI>` - VideoUI 对象数组。
*   **示例**：
    ```javascript
    const vid = new App.VideoUI({...});
    App.Component.VideoUI.Add([vid]);
    ```

#### `Create(jsonData)`
*   **用途**：通过 JSON 数据直接创建并添加单个 VideoUI。
*   **参数**：`Object` - 配置数据（同构造函数参数）。
*   **示例**：
    ```javascript
    App.Component.VideoUI.Create({ videoUIContent: {...}, windowStyle: {...} });
    ```

#### `Creates(jsonDataArray)`
*   **用途**：批量通过 JSON 数据创建 VideoUI。
*   **参数**：`Array<Object>` - 配置数据数组。

#### `Get()`
*   **用途**：获取当前管理器中所有的 VideoUI 对象信息。

---

### 5. 成员函数 (Instance Methods)

针对单个 VideoUI 实例的操作。

```javascript
const obj = new App.VideoUI({...});
```

#### `Update(jsonData)`
*   **用途**：更新当前 VideoUI 的属性（如切换视频源或调整 CSS 样式）。
*   **参数**：`Object` - 新的配置数据。

#### `Delete()`
*   **用途**：删除并销毁当前 VideoUI 元素。