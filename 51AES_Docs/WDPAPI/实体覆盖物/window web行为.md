# Web 渲染窗口 (WindowUI)

**WindowUI** 是基于浏览器 DOM（通常是 iframe）渲染的 2D 窗口元素。与 3D 场景中的 `Window` 实体不同，WindowUI 悬浮于整个 3D 画布之上，适用于显示固定的监控大屏、数据面板或操作弹窗。

### 1. 特性对比

| 特性 | 说明 |
| :--- | :--- |
| **渲染方式** | 基于 Web 浏览器 DOM 渲染，不依赖 UE 引擎渲染。 |
| **优点** | **像素清晰**：内容显示不受 3D 场景分辨率、抗锯齿或透视变形的影响，极其清晰。<br>**性能独立**：主要消耗浏览器渲染性能，不增加 3D 引擎负担。 |
| **缺点** | **位置固定**：默认基于屏幕坐标定位，**不会**跟随 3D 镜头移动、旋转或缩放。 |

---

### 2. 代码示例

```javascript
// 1. 创建 WindowUI 配置对象
const windowUI = new App.WindowUI({
  "windowUIContent": {
    "url": "http://wdpapi.51aes.com/doc-static/images/static/echarts.html" // 嵌入页面的地址
  },
  "windowStyle": {
    // CSS 样式对象，直接作用于 iframe 容器
    "width": "500px",
    "height": "350px",
    "position": "absolute",
    "left": "300px",        // 距离屏幕左侧
    "top": "200px",         // 距离屏幕顶部
    "zIndex": "1000",       // 层级
    "background": "#ffffff",
    "border": "solid 1px #cccccc",
    "borderRadius": "8px",
    "overflowX": "hidden",
    "overflowY": "hidden"
  }
});

// 2. 添加到组件管理器
// 注意：Add 方法接收数组
const res = await App.Component.WindowUI.Add([windowUI]);
console.log(res);
```

---

### 3. 参数详解

#### 构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **windowUIContent** | Object | 是 | 内容配置 |
| &nbsp;&nbsp;*.url* | String | 是 | 窗口加载的网页地址 (支持 http/https 或本地路径) |
| **windowStyle** | Object | 是 | **CSS 样式对象**。<br>支持标准的 CSS 属性（如 `width`, `height`, `left`, `top`, `zIndex`, `background` 等），用于控制窗口在屏幕上的位置和外观。 |

---

### 4. 静态管理函数 (Static Methods)

通过 `App.Component.WindowUI` 命名空间调用的全局管理方法。

#### `Add([object])`
*   **用途**：添加已实例化的 WindowUI 对象。
*   **参数**：`Array<App.WindowUI>` - WindowUI 对象数组。
*   **示例**：
    ```javascript
    const win = new App.WindowUI({...});
    App.Component.WindowUI.Add([win]);
    ```

#### `Create(jsonData)`
*   **用途**：通过 JSON 数据直接创建并添加单个 WindowUI。
*   **参数**：`Object` - 配置数据（同构造函数参数）。
*   **示例**：
    ```javascript
    App.Component.WindowUI.Create({ windowUIContent: {...}, windowStyle: {...} });
    ```

#### `Creates(jsonDataArray)`
*   **用途**：批量通过 JSON 数据创建 WindowUI。
*   **参数**：`Array<Object>` - 配置数据数组。

#### `Get()`
*   **用途**：获取当前管理器中所有的 WindowUI 对象信息。

---

### 5. 成员函数 (Instance Methods)

针对单个 WindowUI 实例的操作。

```javascript
const obj = new App.WindowUI({...});
```

#### `Update(jsonData)`
*   **用途**：更新当前 WindowUI 的样式或内容（如更改 URL 或调整位置大小）。
*   **参数**：`Object` - 新的配置数据。

#### `Delete()`
*   **用途**：删除并销毁当前 WindowUI 元素。