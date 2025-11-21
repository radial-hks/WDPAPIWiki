# 自定义POI (CustomPoi)

**CustomPoi** 是一种高度可定制的 3D 兴趣点（POI）实体。相较于普通 POI，它提供了更精细的标签（Label）布局控制，支持对多行文本单独设置样式、动画及滚动效果，适用于需要展示丰富信息的场景标注。

### 1. 代码示例

```javascript
// 1. 定义 Label 的样式配置

// 1.1 Label 容器样式
const labelStyle = {
  width: 200,
  height: 150,
  visible: true,
  offset: [30, 150], // 相对于 Marker 的偏移 [x, y]
  zIndex: 0, // 0: Marker在上, Label在下; 1: Marker在下, Label在上
  background: [
    "#ffffffff", // 背景颜色 (Hex)
    "https://wdp5-api-debug.51aes.com/static/LabelBg.png" // 背景图片 URL
  ]
};

// 1.2 通用文本样式 (应用于所有行)
const generalLabelStyle = {
  width: 200,
  height: 37,
  fontSize: 14,
  padding: "12 10 1 5", // "上 右 下 左"
  color: "#f6f4f4",
  textAlign: "center",
  autoWrap: false,
  animation: "bottomToTop", // 滚动动画: leftToRight, rightToLeft, topToBottom, bottomToTop
  scrollSpeed: 0 // 滚动速度 (px/s)
};

// 1.3 特定行样式 (覆盖通用样式)
const specificLabelStyle = {
  // content2 对应 labelContent 数组中索引为 1 的元素 (第二行)
  content2: {
    fontSize: 12,
    padding: "1 10 20 5",
    color: "#c9b01c",
    textAlign: "right"
  }
};

// 2. 创建 CustomPoi 实体
const poi = new App.CustomPoi({
  "location": [121.46182747, 31.13989956, 64],
  "poiStyle": {
    // 图标配置
    "markerNormalUrl": "https://wdp5-api-debug.51aes.com/static/newMarker.png",
    "markerActivateUrl": "https://wdp5-api-debug.51aes.com/static/newMarker_active.png",
    "markerSize": [100, 159],
    "markerOffset": [0, 0],
    
    // 标签内容与样式引用
    "labelContent": [
      "Sample Title",           // 第一行 (content1)
      "Sample description",     // 第二行 (content2)
      "This is sample code 1",  // 第三行 (content3)
      "This is sample code 2"   // 第四行 (content4)
    ],
    "labelStyle": labelStyle,
    "generalLabelStyle": generalLabelStyle,
    "specificLabelStyle": specificLabelStyle,
    
    // 2D/3D 可见性与交互
    "visible2D": {
      "camera": {
        "hideDistance": 2000, // 隐藏距离 (米)
        "hideType": "default", // 超出距离表现: none/default/url
        "scaleMode": "2D"      // 透视模式: 2D/3D
      },
      "interaction": {
        "clickTop": true, // 点击置顶
        "hoverTop": true  // 悬停置顶
      },
      "entity": {
        "overlapOrder": 1 // 层级 [1-10]
      }
    }
  },
  "entityName": "myName1",
  "customId": "my-custompoi-id",
  "customData": {
    "data": "myCustomData"
  }
});

// 3. 添加到场景
const res = await App.Scene.Add(poi, {
  calculateCoordZ: {
    coordZRef: "surface", // surface:表面; ground:地面; altitude:海拔
    coordZOffset: 50      // 高度偏移 (米)
  }
});
```

---

### 2. 参数详解

#### 构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **location** | Array | **是** | 坐标位置 `[x, y, z]` |
| **poiStyle** | Object | **是** | POI 样式配置对象，包含 Marker 和 Label 的详细设置 |
| **entityName** | String | 否 | 实体名称 |
| **customId** | String | 否 | 自定义ID |
| **customData** | Object | 否 | 自定义数据 |

#### poiStyle 配置详解

**1. Marker (图标) 配置**

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **markerNormalUrl** | String | **是** | 常态图片 URL。若不使用需设为 `""` |
| **markerActivateUrl**| String | **是** | 激活态(悬停/点击)图片 URL。若不使用需设为 `""` |
| **markerSize** | Array | **是** | 图标尺寸 `[宽, 高]` (像素) |
| **markerOffset** | Array | 否 | 图标偏移量 `[x, y]` |
| **markerVisible** | Boolean| 否 | 图标是否显示 |

**2. Label (标签) 容器配置 (labelStyle)**

| 参数名 | 类型 | 说明 |
| :--- | :--- | :--- |
| **labelContent** | Array | **(在poiStyle下)** 文本内容数组，每个元素代表一行文本 |
| **width** | Number | Label 容器总宽度 |
| **height** | Number | Label 容器总高度。<br>*注：若不设置，则高度由内容行数均分。例如 content 有3行，每行高度即为 总高/3。* |
| **visible** | Boolean| Label 是否显示 |
| **offset** | Array | 相对于 Marker 的偏移量 `[x, y]` |
| **zIndex** | Number | 层级关系。`0`: Marker在上; `1`: Label在上 |
| **background** | Array | 背景配置 `["HEX颜色", "图片URL"]`。颜色与图片可叠加 |

**3. 文本行样式配置**

*   **generalLabelStyle**: 通用样式，应用于所有行。
*   **specificLabelStyle**: 特定行样式，键名为 `content1`, `content2`... 对应 `labelContent` 数组索引。

| 样式属性 | 类型 | 说明 |
| :--- | :--- | :--- |
| **width** | Number | 单行文本区域宽度 |
| **height** | Number | 单行文本区域高度。<br>*注：若设置的高度总和大于容器高度，文本可能会溢出。* |
| **fontSize** | Number | 字体大小 |
| **padding** | String | 内边距 "上 右 下 左" (如 "10 10 10 10") |
| **color** | String | 字体颜色 (Hex) |
| **textAlign** | String | 对齐方式: `center`, `left`, `right` |
| **autoWrap** | Boolean| 是否自动换行 |
| **animation** | String | 滚动动画方向: `leftToRight`, `rightToLeft`, `topToBottom`, `bottomToTop` |
| **scrollSpeed** | Number | 滚动速度 (px/s) |

**4. 可见性与交互 (visible2D)**

| 分类 | 参数名 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| **camera** | hideDistance | Number | 相机距离超过此值(米)时隐藏 POI |
| | hideType | String | 隐藏表现: `none`(完全隐藏), `default`(显示圆圈), `url`(显示自定义图) |
| | url | String | 自定义隐藏图标 URL (当 hideType='url' 时生效) |
| | size | Array | 自定义隐藏图标尺寸 |
| | scaleMode | String | `2D`: 不随距离缩放; `3D`: 近大远小 |
| **interaction**| clickTop | Boolean| 点击时是否置顶 |
| | hoverTop | Boolean| 悬停时是否置顶 |
| **entity** | overlapOrder | Number | 2D模式下的覆盖层级 [1-10] |

#### 效果预览
![](http://wdpapi-admin.51aes.com/public/content/85e4c4b0-bde8-11f0-a2af-f508d78efe52.png)

---

### 3. 成员函数 (Methods)

```javascript
const obj = new App.CustomPoi({...});
```

#### `Update(data)`
*   **用途**：更新 CustomPoi 实体的属性。
*   **参数**：`data` (Object) - 结构同 `Add` 参数。

#### `SetVisible(visible)`
*   **用途**：控制实体的显示与隐藏。
*   **参数**：`boolean` - `true` 显示；`false` 隐藏。

#### `Get()`
*   **用途**：获取当前 CustomPoi 实体的配置信息。

#### `Delete()`
*   **用途**：删除并销毁该实体。

---

### 4. 事件 (Events)

支持以下交互事件（需确保已开启场景事件监听）：

*   `onClick(ev)` - 鼠标点击时触发
*   `onMouseEnter(ev)` - 鼠标移入时触发
*   `onMouseOut(ev)` - 鼠标移出时触发

**事件注册示例：**
```javascript
obj.onClick(ev => {
  const clickedPoi = ev.result.object;
  console.log("点击了 CustomPoi:", clickedPoi);
});
```