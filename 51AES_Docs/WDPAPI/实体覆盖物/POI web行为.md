# Web UI 节点 (PoiUI)

**PoiUI** 是基于浏览器 DOM 渲染的 2D 界面元素。与 UE（Unreal Engine）渲染的 3D POI 不同，PoiUI 直接显示在屏幕上，通常用于创建 HUD（平视显示器）风格的固定 UI 元素。

### 1. 特性对比

| 特性 | 说明 |
| :--- | :--- |
| **渲染方式** | 基于 Web 浏览器 DOM 渲染，不依赖 UE 引擎渲染。 |
| **优点** | **像素清晰**：不受 3D 场景抗锯齿或分辨率缩放影响，文字和图标极度清晰。<br>**性能开销**：取决于 Web 页面 DOM 数量，独立于 3D 场景复杂度。 |
| **缺点** | **位置固定**：默认基于屏幕坐标定位（如 CSS 的 absolute），**不会**跟随 3D 镜头移动或缩放（类似于屏幕水印或操作面板）。 |

---

### 2. 代码示例

```javascript
// 1. 创建 PoiUI 配置对象
const poiUI = new App.PoiUI({
  "poiUIContent": {
    "normalImage": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
    "activeImage": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
    "content": "<div>自定义HTML内容</div>" // 可选：嵌入HTML字符串
  },
  "windowStyle": {
    "width": "79px",
    "height": "180px",
    "position": "absolute", // 绝对定位
    "left": "500px",        // 屏幕左侧距离
    "top": "200px",         // 屏幕顶部距离
    "zIndex": "1000",       // 层级
    "background": "none"    // 背景样式
  }
});

// 2. 添加到组件管理器中进行渲染
const res = await App.Component.PoiUI.Add([poiUI]);
console.log(res);
```

---

### 3. 参数详解

#### 构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **poiUIContent** | Object | 是 | 内容配置 |
| &nbsp;&nbsp;*.normalImage* | String | 否 | 常态图片 URL |
| &nbsp;&nbsp;*.activeImage* | String | 否 | 激活态（点击/悬停）图片 URL |
| &nbsp;&nbsp;*.content* | String | 否 | 自定义 HTML 内容字符串 |
| **windowStyle** | Object | 是 | **CSS 样式对象**。<br>直接映射为 DOM 元素的 style 属性，支持标准的 CSS 属性（如 `width`, `height`, `left`, `top`, `zIndex` 等）。 |

---

### 4. 静态管理函数 (Static Methods)

通过 `App.Component.PoiUI` 命名空间调用的全局管理方法。

#### `Add([object])`
*   **用途**：添加已实例化的 PoiUI 对象。
*   **参数**：`Array<App.PoiUI>` - PoiUI 对象数组。
*   **示例**：
    ```javascript
    const ui = new App.PoiUI({...});
    App.Component.PoiUI.Add([ui]);
    ```

#### `Create(jsonData)`
*   **用途**：通过 JSON 数据直接创建并添加单个 PoiUI。
*   **参数**：`Object` - 配置数据（同构造函数参数）。
*   **示例**：
    ```javascript
    App.Component.PoiUI.Create({ poiUIContent: {...}, windowStyle: {...} });
    ```

#### `Creates(jsonDataArray)`
*   **用途**：批量通过 JSON 数据创建 PoiUI。
*   **参数**：`Array<Object>` - 配置数据数组。

---

### 5. 成员函数 (Instance Methods)

针对单个 PoiUI 实例的操作。

```javascript
const obj = new App.PoiUI({...});
```

#### `Update(jsonData)`
*   **用途**：更新当前 PoiUI 的样式或内容。
*   **参数**：`Object` - 新的配置数据。

#### `Get()`
*   **用途**：获取当前 PoiUI 的属性信息。

#### `Delete()`
*   **用途**：删除并销毁当前 PoiUI 元素。