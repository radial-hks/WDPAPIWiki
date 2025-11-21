这里是为您优化后的Markdown文档。我已经对代码进行了格式化，重构了复杂的参数表格，修正了拼写错误（如 `Updata` -> `Update`），并对文档结构进行了逻辑分层，使其更加美观易读。

---

# 兴趣点 (POI)

**POI (Point of Interest)** 用于在三维场景中创建图文标签，支持图标（Marker）与文本标签（Label）的组合展示，常用于标注建筑、设施或特定地点。

### 1. 基础示例

通过 `App.Poi` 构造函数创建实体，并使用 `App.Scene.Add` 添加到场景中。

```javascript
// 1. 配置 POI 属性
const poi = new App.Poi({
  "location": [121.50007292, 31.22579403, 30],
  "poiStyle": {
    // Marker 图标配置
    "markerVisible": true,
    "markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
    "markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
    "markerSize": [100, 228], // [宽, 高]
    
    // Label 标签配置
    "labelVisible": true,
    "labelBgImageUrl": "http://wdpapi.51aes.com/doc-static/images/static/LabelBg.png",
    "labelBgSize": [200, 50], // [宽, 高]
    "labelBgOffset": [50, 200], // 相对于 Marker 中心的偏移 [x, y]
    "labelTop": true, // Label 是否在 Marker 上层
    
    // 文本内容配置
    "labelContent": ["文本内容A", "ff0000ff", "24"], // [内容, 颜色Hex, 字号]
    "labelContentOffset": [5, 5], // 相对于 Label 背景左上角的偏移
    "labelContentJustification": "Left", // 对齐方式
    "labelContentAutoWrap": true, // 自动换行
    "textBoxWidth": 80, // 文本区域宽度
    "scrollSpeed": 2, // 滚动速度
    "scrollPolicy": "default" // 滚动策略
  },
  "entityName": "myName",
  "customId": "myId1",
  "customData": {
    "data": "myCustomData"
  },
  "bVisible": true,
  "visible2D": {
    "camera": {
      "hideDistance": 2000,  // 隐藏距离(米)
      "hideType": "default", // 超出距离表现: none/default/url
      "scaleMode": "2D"      // 透视影响: 2D/3D
    },
    "interaction": {
      "clickTop": true, // 点击置顶
      "hoverTop": true  // 悬停置顶
    },
    "entity": {
      "overlapOrder": 1 // 2D模式下的层级 [1~10]
    }
  }
});

// 2. 添加到场景
const res = await App.Scene.Add(poi, {
  calculateCoordZ: {
    coordZRef: "surface", // surface:表面; ground:地面; altitude:海拔
    coordZOffset: 50      // 高度偏移(单位:米)
  }
});

// 注意：若希望直接使用 location 中的 Z 值，可省略 calculateCoordZ 参数：
// const res = await App.Scene.Add(poi);
```

---

### 2. 参数详解

#### 2.1 基础构造参数

| 参数名 | 类型 | 必填 | 说明 |
| :--- | :--- | :---: | :--- |
| **location** | Array | **是** | 坐标位置 `[x, y, z]` |
| **poiStyle** | Object | 否 | 样式配置对象，详见下表 [2.2 POI样式] |
| **visible2D** | Object | 否 | 2D/3D可见性与交互配置，详见下表 [2.3 可见性配置] |
| **bVisible** | Boolean | 否 | 全局可见性 (`true`/`false`) |
| **entityName** | String | 否 | 实体名称 |
| **customId** | String | 否 | 自定义ID，便于索引 |
| **customData** | Object | 否 | 用户自定义数据 |

#### 2.2 POI样式 (poiStyle)

| 参数名 | 类型 | 默认/范围 | 说明 |
| :--- | :--- | :--- | :--- |
| **markerVisible** | Boolean | true | 是否显示图标 |
| **markerNormalUrl** | String | - | **(必填)** 正常状态图片URL (支持http/https或本地file协议) |
| **markerActivateUrl**| String | - | **(必填)** 激活状态(悬停/点击)图片URL |
| **markerSize** | Array | - | **(必填)** 图标大小 `[宽, 高]` (像素) |
| **labelVisible** | Boolean | true | 是否显示标签背景及文字 |
| **labelBgImageUrl** | String | - | 标签背景图片URL |
| **labelBgSize** | Array | - | 标签背景大小 `[宽, 高]` (像素) |
| **labelBgOffset** | Array | [0,0] | 标签相对于Marker中心的偏移 `[x, y]` (x正向右, y正向上) |
| **labelTop** | Boolean | false | 标签是否显示在Marker图层之上 |
| **labelContent** | Array | - | 富文本内容 `["文本", "颜色HEXA", "字号"]` <br> *字号计算建议: 期望字号 * (高/宽)* |
| **labelContentOffset**| Array | [5,5] | 文本相对于标签背景左上角的偏移 `[x, y]` (x正向右, y正向下) |
| **labelContentJustification**| String| Left | 对齐方式: `Left`, `Center`, `Right` |
| **labelContentAutoWrap**| Boolean | false | 文本是否自动换行 |
| **textBoxWidth** | Number | 100 | 文本框宽度 |
| **scrollSpeed** | Number | 0 | 文本滚动速度 (0为不滚动) |
| **scrollPolicy** | String | default | 滚动策略: `default` (超长时滚动), `always` (总是滚动) |

#### 2.3 可见性配置 (visible2D)

| 分类 | 参数名 | 类型 | 取值范围 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| **camera** | hideDistance | Number | >0 | 相机超过此距离(米)时隐藏实体 |
| | hideType | String | none, default, url | 超出距离后的表现: <br>`none`: 不显示<br>`default`: 显示圆圈<br>`url`: 显示自定义缩略图 |
| | url | String | - | 当 `hideType` 为 "url" 时的图片地址 |
| | size | Array | [10, 10] | 缩略图大小 |
| | scaleMode | String | 2D, 3D | 透视影响: <br>`2D`: 不近大远小，受 overlapOrder 影响<br>`3D`: 近大远小 |
| **interaction**| clickTop | Boolean| true, false | 点击时是否置于最上层 (优先级高于hover) |
| | hoverTop | Boolean| true, false | 鼠标悬停时是否置于最上层 |
| **entity** | overlapOrder | Number | [1~10] | 2D模式下的层级权重，数值越大越靠前 |

#### 效果预览
![](http://wdpapi-admin.51aes.com/public/content/696a9380-8426-11ee-84a0-b51ac777c701.jpeg)

---

### 3. 成员函数 (Methods)

```javascript
const obj = new App.Poi({...});
```

#### `Update(data)`
*   **用途**：更新 Poi 实体的属性。
*   **参数**：`data` (Object) - 结构同 `Add` 或构造函数中的参数。

#### `SetVisible(visible)`
*   **用途**：控制实体的显示与隐藏。
*   **参数**：`boolean` - `true` 显示；`false` 隐藏。

#### `Get()`
*   **用途**：获取当前 Poi 实体的所有属性信息。

#### `Delete()`
*   **用途**：从场景中删除该实体。

---

### 4. 事件 (Events)

支持以下交互事件：

*   **`onClick(event)`**：鼠标左键点击时触发。
*   **`onMouseEnter(event)`**：鼠标移入图标时触发。
*   **`onMouseOut(event)`**：鼠标移出图标时触发。

**事件示例：**
```javascript
obj.onClick(ev => {
  const poiObj = ev.result.object;
  console.log("Clicked POI:", poiObj);
});
```

---

### 5. 进阶示例：POI 结合 Window (弹窗)

此示例展示了如何创建一个 POI，并在同一位置创建一个内嵌 HTML 的 Window 窗口，同时注册 Web 事件交互。

```javascript
// 1. 注册前端交互事件监听
await App.Renderer.RegisterSceneEvent([
  {
    name: 'OnWebJSEvent',
    func: async (res) => {
      // 接收 Window 内嵌页面 window.callHandler 发送的数据
      console.log("收到Web事件:", res);
    }
  }
]);

// 2. 定义 POI 和 Window 数据
const jsonData = [
  {
    "type": "Poi",
    "location": [-294.15355414, -346.31192099, 77],
    "customId": "myPoi-id-1",
    "entityName": "myPoi",
    "poiStyle": {
      "markerNormalUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerNormal.png",
      "markerActivateUrl": "http://wdpapi.51aes.com/doc-static/images/static/markerActive.png",
      "markerSize": [100, 228],
      "labelVisible": false // 仅显示图标，不显示自带Label
    }
  },
  {
    "type": "Window",
    "location": [-294.15355414, -346.31192099, 77], // 位置与POI一致
    "customId": "myPoi-id-1_window",
    "entityName": "myPoi_window",
    "windowStyle": {
      "url": "https://wdpapi.51aes.com/doc-static/sample1.html", // 内嵌网页地址
      "size": [500, 320],
      "offset": [52, 176] // 调整窗口相对于坐标点的偏移
    }
  }
];

// 3. 批量创建实体
const res = await App.Scene.Creates(jsonData, {
  "calculateCoordZ": {
    "coordZRef": "surface",
    "coordZOffset": 200
  }
});

// 4. 聚焦视角
if (res.success) {
  await App.CameraControl.Focus({
    "rotation": {
      "pitch": -40, // 俯仰角
      "yaw": -90    // 偏航角 (北向)
    },
    "distanceFactor": 0.15, // 聚焦距离倍率
    "flyTime": 1,           // 飞行时间
    "entity": res.result.objects // 聚焦目标
  });
}
```